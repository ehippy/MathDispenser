import subprocess
import config


def speak(text: str) -> None:
    piper = subprocess.Popen(
        [config.PIPER_BINARY, "--model", config.PIPER_MODEL, "--output-raw"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    aplay = subprocess.Popen(
        ["aplay", "-r", "22050", "-f", "S16_LE", "-c", "1", "-t", "raw"],
        stdin=piper.stdout,
        stderr=subprocess.DEVNULL,
    )
    piper.stdin.write(text.encode())
    piper.stdin.close()
    piper.wait()
    aplay.wait()
