# 🎤 Voice Clap Launcher
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A Python desktop assistant that launches Visual Studio Code using an offline wake word and real-time audio event detection.

The system continuously listens for the wake word **"Jarvis"**, confirms activation through speech feedback, and triggers an application launch after detecting a double clap.

---

## ✨ Features

* 🔊 **Offline wake word detection** using Picovoice Porcupine
* 👏 **Real-time double clap detection** via microphone signal processing
* 🗣️ **Voice feedback** with process-isolated text-to-speech
* 🎧 **Automatic microphone selection** (laptop, wired, Bluetooth supported)
* 🔁 **Continuous multi-cycle operation**
* ⚡ **Low-latency interaction flow**

---

## 🧠 How it works

1. The assistant listens continuously for the wake word **"Jarvis"**
2. When detected, the assistant responds **"Yes"**
3. The system waits for a **double clap**
4. After confirmation, **Visual Studio Code** is launched automatically

---

## 🏗️ Project Architecture

```
voice_clap_launcher/
│
├── main.py          # Workflow controller
├── wake_word.py     # Offline wake word detection (Porcupine)
├── clap_detector.py # Double clap detection logic
├── actions.py       # Application automation + TTS trigger
├── tts_worker.py    # Isolated speech synthesis process
└── requirements.txt # Dependencies
```

---

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/voice-clap-launcher.git
cd voice-clap-launcher
```

### 2. Create virtual environment (recommended)

```bash
python -m venv .venv
```

Activate:

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Picovoice Access Key

This project uses Picovoice Porcupine for offline wake word detection.

1. Create a free account at
   https://console.picovoice.ai/
2. Copy your **AccessKey**
3. Paste it inside:

```python
wake_word.py
ACCESS_KEY = "YOUR_KEY"
```

---

## ▶️ Running the assistant

```bash
python main.py
```

Then:

```
Say "Jarvis"
Clap twice
```

Visual Studio Code will open.

---

## 🎯 Technical Highlights

* Real-time audio stream processing using PortAudio
* Event-based acoustic pattern detection
* Offline neural wake word inference
* Multi-process audio pipeline to avoid playback–record conflicts
* Automatic device abstraction through default input routing

---

## 🚀 Future Improvements (Optional)

* GUI control panel
* Custom wake word training
* Startup integration
* Multi-command assistant routing
* Cross-platform packaging

---

## 👤 Author

**Karunya M**

---

## 📜 License
