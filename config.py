# GPIO pin numbers (BOARD numbering — update once wired)
BUTTON_PIN = 11
DISPENSER_PIN = 13
DISPENSE_PULSE_MS = 500

# LLM
LLM_BASE_URL = "http://neuralforge.local:13305/v1"
LLM_MODEL = "your-model-name"  # fill in the model name from your server
LLM_DIFFICULTY = "elementary school"

# TTS (piper binary + voice model)
PIPER_BINARY = "/usr/local/bin/piper"
PIPER_MODEL = "/opt/piper/en_US-lessac-medium.onnx"

# STT (faster-whisper)
WHISPER_MODEL = "base"
RECORD_SECONDS = 6
SAMPLE_RATE = 16000
