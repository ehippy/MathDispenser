import time

try:
    import Jetson.GPIO as GPIO
    _MOCK = False
except ImportError:
    # Allow development/testing without the Jetson GPIO library installed
    GPIO = None
    _MOCK = True

import config


def setup() -> None:
    if _MOCK:
        print("[GPIO mock] setup()")
        return
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(config.BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.setup(config.DISPENSER_PIN, GPIO.OUT, initial=GPIO.LOW)


def wait_for_button() -> None:
    if _MOCK:
        input("[GPIO mock] Press Enter to simulate button press...")
        return
    GPIO.wait_for_edge(config.BUTTON_PIN, GPIO.FALLING)


def dispense() -> None:
    if _MOCK:
        print(f"[GPIO mock] dispense() — pulse {config.DISPENSE_PULSE_MS}ms on pin {config.DISPENSER_PIN}")
        return
    GPIO.output(config.DISPENSER_PIN, GPIO.HIGH)
    time.sleep(config.DISPENSE_PULSE_MS / 1000)
    GPIO.output(config.DISPENSER_PIN, GPIO.LOW)


def cleanup() -> None:
    if _MOCK:
        print("[GPIO mock] cleanup()")
        return
    GPIO.cleanup()
