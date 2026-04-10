import json
import queue
import sounddevice as sd
import vosk
import config

_model: vosk.Model | None = None

# Vosk model path — download from https://alphacephei.com/vosk/models
# Recommended: vosk-model-small-en-us-0.15 (40MB, fast, accurate enough for kids)
VOSK_MODEL_PATH = "/opt/vosk/vosk-model-small-en-us-0.15"


def init() -> None:
    global _model
    vosk.SetLogLevel(-1)
    print("Loading Vosk model...")
    _model = vosk.Model(VOSK_MODEL_PATH)
    print("Vosk ready.")


def record_and_transcribe() -> str:
    rec = vosk.KaldiRecognizer(_model, config.SAMPLE_RATE)
    q: queue.Queue[bytes] = queue.Queue()

    def callback(indata, frames, time, status):
        q.put(bytes(indata))

    transcript = ""
    with sd.RawInputStream(
        samplerate=config.SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback,
    ):
        print("Listening...")
        deadline = config.RECORD_SECONDS * (config.SAMPLE_RATE // 8000)
        for _ in range(deadline):
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                partial = result.get("text", "")
                if partial:
                    transcript = partial

    # Grab anything left in the final result
    final = json.loads(rec.FinalResult())
    final_text = final.get("text", "").strip()
    if final_text:
        transcript = final_text

    print(f"Heard: {transcript!r}")
    return transcript
