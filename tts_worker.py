import pyttsx3
import sys

engine = pyttsx3.init()

text = " ".join(sys.argv[1:])

engine.say(text)
engine.runAndWait()