# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

`mathdispenser` is a Python 3.6+ project managed with [uv](https://github.com/astral-sh/uv).

## Commands

```bash
# Install dependencies
uv sync

# Run the application
uv run python main.py

# Add a dependency
uv add <package>
```

## Architecture

A physical candy-dispensing quiz machine running on an NVIDIA Jetson (aarch64). Flow: button press → LLM generates question → piper-tts speaks it → vosk transcribes the kid's spoken answer → LLM grades it → correct answer pulses a GPIO pin to dispense a treat.

```
main.py      — main loop
config.py    — all tuneable constants (GPIO pins, URLs, model name, difficulty)
llm.py       — question generation + answer grading via openai-compatible client
tts.py       — piper-tts subprocess wrapper (binary, not Python package)
stt.py       — vosk speech-to-text + sounddevice mic recording
gpio_hw.py   — Jetson GPIO: button input + dispenser output pulse
               (auto-mocks itself if Jetson.GPIO is unavailable — uses Enter key for button)
```

**Key config to set before running** (`config.py`):
- `LLM_MODEL` — model name on your neuralforge.local server
- `BUTTON_PIN` / `DISPENSER_PIN` — GPIO BOARD pin numbers once wired
- `stt.VOSK_MODEL_PATH` — path to downloaded vosk model

**One-time setup:**
- piper binary + voice model: download from the piper releases page, place at paths in `config.py`
- vosk model: download `vosk-model-small-en-us-0.15` from alphacephei.com/vosk/models, extract to `/opt/vosk/`
