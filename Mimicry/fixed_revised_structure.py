import time
import pyttsx3
import speech_recognition as sr
import random
import string

def speak(text):
    engine = pyttsx3.init()
    print(text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.5)


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        print("Finished listening")
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()
    except Exception as e:
        print("Error:", e)
        return ""


class DYNAMIC_RESPONSES:
    def __init__(self):
        self.good_words = ["hard-working", "motivated", "effective","communicator","teamwork"]
        self.bad_words = ["bored", "lazy", "introverted"]
array = DYNAMIC_RESPONSES()
def wait_for_response():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        # Wait until the user starts speaking,

        audio = recognizer.listen(source)

        print("Finished listening")

    try:
        print("Recognizing...")

        text = recognizer.recognize_google(audio)

        print("You said:", text)

        return text.lower()

    except Exception as e:
        print("Error:", e)
        return ""

    except Exception as e:
        print("Error:", e)
        return ""



def load_words(filename):
    words = []
    try:
        with open(filename, "r") as file:
            for word in file.read().split():
                words.append(word.lower())
    except FileNotFoundError:
        print(f"File not found: {filename}")
    return words


def score_answer(answer, good_words, bad_words):
    score = 0
    if not answer:
        return score

    words = answer.lower().split()
    for word in words:
        if word in good_words:
            score += 1
        if word in bad_words:
            score -= 1
    return score


def loop():
    speak("Tell me about yourself.")

    answer = wait_for_response()
    time.sleep(2)
    score = score_answer(answer, array.good_words, array.bad_words)

    print(f"Score: {score}")

    if score < 0:
        bad_examples = random.sample(
            array.bad_words,
            min(3, len(array.bad_words))
        )

        good_examples = random.sample(
            array.good_words,
            min(3, len(array.good_words))
        )
        time.sleep(2)
        speak(
            f"Your answer included negative words such as "
            f"{', '.join(bad_examples)}. "
            f"Try using more positive language such as "
            f"{', '.join(good_examples)}."
        )

    elif score == 0:
        good_examples = random.sample(
            array.good_words,
            min(3, len(array.good_words))
        )
        time.sleep(2)
        speak(
            f"I couldn't identify many positive qualities. "
            f"Try including words such as "
            f"{', '.join(good_examples)}."
        )

    elif 1 <= score <= 2:
        time.sleep(2)
        speak(
            "Good start. Try expanding your answer with more detail about "
            "your experience and strengths."
        )

    elif 3 <= score <= 5:
        time.sleep(2)
        speak(
            "Good answer. You highlighted several positive qualities. "
            "Consider adding a real example to strengthen your response."
        )

    else:
        time.sleep(2)
        speak(
            "Excellent answer. You communicated your strengths clearly and "
            "used positive language."
        )


def main():

    while True:
        answer = wait_for_response()

        if "ready" in answer:
            speak("Great. Let's begin.")
            loop()
            break

        else:
            speak("I'm still waiting for you to say you're ready.")


main()