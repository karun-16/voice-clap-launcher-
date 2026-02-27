from wake_word import listen_wake_word
from clap_detector import detect_double_clap
from actions import open_vscode, speak
import time

print("Assistant ready. Say Jarvis.")

try:
    while True:
        if listen_wake_word():
            speak("Yes")
            time.sleep(0.2)

            if detect_double_clap():
                open_vscode()

except KeyboardInterrupt:
    print("Assistant stopped")