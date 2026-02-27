import subprocess
import sys
import os

def speak(text):
    script = os.path.join(os.path.dirname(sys.executable), "tts_worker.exe")
    subprocess.Popen([script, text])

def open_vscode():
    speak("Opening Visual Studio Code")
    try:
        subprocess.Popen("code")
    except:
        subprocess.Popen(r"C:\Users\mkaru\AppData\Local\Programs\Microsoft VS Code\Code.exe")