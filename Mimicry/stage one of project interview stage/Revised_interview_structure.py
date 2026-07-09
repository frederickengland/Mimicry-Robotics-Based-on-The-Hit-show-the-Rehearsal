import speech_recognition as sr
import time
import pyttsx3

# Initialise the speech engine once
engine = pyttsx3.init()


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

        print("Finished listening")

    try:
        print("Recognizing...")

        text = recognizer.recognize_google(audio)

        print("You said:", text)

        return text.lower()

    except Exception as e:
        print("Error:", e)
        return ""


def speak(text):
    print(text)

    engine.say(text)

    engine.runAndWait()

    time.sleep(0.5)


def loop():
    speak("Tell me about yourself.")

    answer = listen()

    if answer == "good":
        speak("Good answer.")
    else:
        speak("Bad answer.")


def main():
    answer = listen()

    if "ready" in answer:
        loop()
    else:
        speak("I didn't hear that you were ready.")


main()