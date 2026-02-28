# 🧠 Jarvis - Voice Controlled Virtual Assistant (Python)

Jarvis is a voice-controlled desktop assistant built using Python.  
It can listen to voice commands, process them, and perform various tasks such as opening websites, searching Wikipedia, telling jokes, playing songs, and more.

This project was built as a foundational AI assistant system and serves as the base version before developing an advanced modular architecture.

---

## 🚀 Features

### 🎤 Voice Recognition
- Listens to user commands using `SpeechRecognition`
- Uses microphone input
- Converts speech to text using Google Speech API

### 🔊 Text-to-Speech
- Speaks responses using `pyttsx3`
- Fully offline speech engine

### 🌐 Web Automation
- Open websites (YouTube, Google, etc.)
- Play YouTube videos
- Perform Google searches

### 📖 Wikipedia Search
- Fetches summaries from Wikipedia
- Speaks summarized results

### 😂 Entertainment
- Tells random jokes using `pyjokes`

### 📱 WhatsApp Messaging
- Sends WhatsApp messages using `pywhatkit`

### 🖥 System Interaction
- Opens applications
- Executes system-level commands

---

## 🧩 Technologies Used

- Python 3.12
- SpeechRecognition
- pyttsx3
- PyAudio
- Wikipedia
- pywhatkit
- pyjokes
- requests

---

 ## 🎯 How It Works

1. Jarvis initializes the speech engine.
2. It listens for user commands.
3. Converts speech to text.
4. Matches keywords in the command.
5. Executes corresponding task.
6. Speaks back the response.

---

