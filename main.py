import gpio_hw
import stt
import tts
import llm
import scoreboard
import config


def main():
    gpio_hw.setup()
    stt.init()
    score = scoreboard.load_score()
    print(f"MathDispenser ready! Difficulty: {config.LLM_DIFFICULTY}, Score: {score['correct']} correct")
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
            new_score = scoreboard.update_score(score, correct)
            new_milestones = scoreboard.get_new_milestones(new_score)
            announce = scoreboard.announce(new_score, new_milestones)
            if correct:
                if new_milestones:
                    tts.speak("That's right! Great job! " + "\n".join(new_milestones))
                else:
                    tts.speak("That's right! Great job! Here is your treat!")
                gpio_hw.dispense()
            else:
                if announce:
                    tts.speak(announce)
                else:
                    tts.speak("Not quite — but good try! Give it another shot next time!")
    finally:
        gpio_hw.cleanup()


if __name__ == "__main__":
    main()
