# MathDispenser

A physical candy-dispensing quiz machine. Kid presses a button, gets asked a question, speaks the answer, and if they're right — a treat drops.

Runs on an NVIDIA Jetson Nano. Questions and answer grading come from a local LLM. Speech is handled entirely on-device.

## How it works

```
button press
    → LLM generates a question (math, trivia, reasoning)
    → piper-tts speaks it aloud
    → vosk listens to the kid's answer
    → LLM grades it (generously)
    → correct: GPIO pulses the dispenser + "Here's your treat!"
    → wrong: encouragement, back to idle
```

### Scoreboard

The machine tracks scores across sessions in `scoreboard.json`:

- **Correct / incorrect** counts
- **Streak** tracking (resets on wrong answers, tracks max)
- **Milestones** at 5, 10, 25, 50, and 100 correct answers with celebratory TTS
- **Decade celebrations** every 10 correct answers ("You've got 20 right. Nice work!")

Score persists between restarts — the machine greets you with your current score on startup.

## Hardware

- NVIDIA Jetson Nano
- Momentary button wired to GPIO (BOARD pin 11)
- Servo or solenoid dispenser wired to GPIO (BOARD pin 13)
- USB speaker/mic combo (Jabra SPEAK 410 or similar)

## Dependencies

Python deps are managed with [uv](https://github.com/astral-sh/uv):

```bash
uv sync
```

Two things to install manually:

**piper-tts** — download the binary and a voice model from the [piper releases page](https://github.com/rhasspy/piper/releases):
```bash
sudo cp piper /usr/local/bin/piper
sudo mkdir -p /opt/piper
sudo cp en_US-lessac-medium.onnx en_US-lessac-medium.onnx.json /opt/piper/
```

**Vosk model** — download `vosk-model-small-en-us-0.15` from [alphacephei.com/vosk/models](https://alphacephei.com/vosk/models):
```bash
sudo mkdir -p /opt/vosk
sudo tar -xzf vosk-model-small-en-us-0.15.tar.gz -C /opt/vosk/
```

## Configuration

Edit `config.py` before running:

| Setting | Description |
|---|---|
| `LLM_BASE_URL` | Your OpenAI-compatible LLM endpoint |
| `LLM_MODEL` | Model name on that server |
| `LLM_DIFFICULTY` | Question difficulty (e.g. `"elementary school"`) |
| `BUTTON_PIN` | GPIO BOARD pin number for the button |
| `DISPENSER_PIN` | GPIO BOARD pin number for the dispenser |
| `DISPENSE_PULSE_MS` | How long to hold the dispenser pin HIGH (ms) |

## Running

```bash
uv run python main.py
```

If `Jetson.GPIO` isn't available (e.g. on a dev machine), GPIO mocks automatically — the button becomes an Enter key press so you can test the full flow without hardware.
