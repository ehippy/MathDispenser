import gpio_hw
import stt
import tts
import llm
import config


def main():
    gpio_hw.setup()
    stt.init()
    print(f"MathDispenser ready! Difficulty: {config.LLM_DIFFICULTY}")
    try:
        while True:
            tts.speak("Press the button when you're ready for your question!")
            gpio_hw.wait_for_button()
            tts.speak("Here is your question.")
            question = llm.generate_question(config.LLM_DIFFICULTY)
            print(f"Question: {question}")
            tts.speak(question)
            tts.speak("Go ahead and answer!")
            transcript = stt.record_and_transcribe()
            if not transcript:
                tts.speak("I didn't catch that. Try again next time!")
                continue
            correct = llm.grade_answer(question, transcript)
            if correct:
                tts.speak("That's right! Great job! Here is your treat!")
                gpio_hw.dispense()
            else:
                tts.speak("Not quite — but good try! Give it another shot next time!")
    finally:
        gpio_hw.cleanup()


if __name__ == "__main__":
    main()
