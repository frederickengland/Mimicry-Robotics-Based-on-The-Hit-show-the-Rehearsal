import speech_recognition as sr
import time
import pyttsx3

# Initialise the speech engine once
engine = pyttsx3.init()


class DYNAMIC_RESPONSES:
    def __init__(self):
        self.Guilty_answer = (
            "I want him back so bad. I wish I never poisoned him. "
            "I would give all this money back if it meant he would be back with me."
        )

        self.Innocent_answer = (
            "I'm grateful for our time together and I just wish I had met him sooner, "
            "before the tumour on his head."
        )


array = DYNAMIC_RESPONSES()


def officer_speak(text):
    print("Officer:", text)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)


def rachel_speak(text):
    print("Rachel:", text)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)


def practice_run():

    A = 0
    B = 0

    officer_speak(
        "So Rachel, sorry to be meeting like this but we have some questions we hope you could help us with."
    )

    rachel_speak("Of course officer.")

    # Example user choice
    question = input("Type A or B: ").upper()

    if question == "A":
        rachel_speak("Answer A")
        A += 1

    else:
        rachel_speak("Answer B")
        B += 1

    officer_speak("Okay, thank you for your honesty.")

    if A != 0:
        officer_speak("Do you miss your husband?") # these need to be the next question really but for demo we'll stick with it and go back and make the state machine and then go back to this fix it and then start building dynamic responses.
        rachel_speak(array.Guilty_answer)

    if B != 0:
        officer_speak("It must be hard going about your business. I can tell you miss him.")
        rachel_speak(array.Innocent_answer)