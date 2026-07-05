# Let’s build off talking and keywords having key effects.
# So say the speaker says something emotional have an output related to that, so an angry word a motor starts.
import speech_recognition as sr
import time
import pyttsx3
import serial
# Arduino connection
arduino = serial.Serial(
    port='COM9',
    baudrate=115200,
    timeout=.1
)
def happy():
    # like a bright light
    arduino.write(b'1')
    time.sleep(0.05)
    return arduino.readline()
def sad():
# darker light
    arduino.write(b'0')
    time.sleep(0.05)
    return arduino.readline()
class emotions:
    def __init__(self):
        self.happy = ("cool", "nice", "good", "thank")
        self.sad = ("uncool", "switch it off","bad")
        self.statement_one = ("I want to thank everyone that gave positive words of affirmation... Oh they were so good")
        self.statement_two = ("why did you to leave me, that's bad of you, I can't switch off I could do with some positive words of affirmation")


# for every word in self.happy in self.statement happy() else nothing
# for every word in self.sad in self.statement sad() else nothing

# or is it if word in statement_one is in self.happy then happy()

