# Use Python 3.12 to run
import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import subprocess
import time

# -------------------------------
# 🔊 AI Voice Function (Reinit each time)
# -------------------------------
def speak(audio):

    print(f"SPEAKING: {audio}")  # Debug print
    engine = pyttsx3.init('sapi5')     # reinitialize to avoid silent bug
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(audio)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.3)

def wishMe():
    """Greets the user according to the time of day."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    speak(f"{greeting} Sir, welcome. How may I help you?")

# -------------------------------
# 🎤 Voice Command Input
# -------------------------------
def takeCommand():
    """Takes microphone input from the user and returns a recognized string."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query
    except Exception:
        print("Say that again please...")
        return None

# -------------------------------
# ✉️ Send Email Function
# -------------------------------
def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('youremail@gmail.com', 'your-password')
        server.sendmail('youremail@gmail.com', to, content)
        server.close()
    except Exception as e:
        print(e)
        speak("Sorry Sir. I am not able to send this email")

# -------------------------------
# 🚀 Main JARVIS Loop
# -------------------------------
if __name__ == "__main__":
    wishMe()

    while True:
        query = takeCommand()
        if query is None:
            continue
        query = query.lower()

        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find that page on Wikipedia.")
            except wikipedia.exceptions.DisambiguationError:
                speak("Multiple results found. Please be more specific.")

        elif 'open youtube' in query:
            speak("Opening YouTube for you, Sir")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google for you, Sir")
            webbrowser.open("https://www.google.com")

        elif 'open github' in query:
            speak("Opening GitHub for you, Sir")
            webbrowser.open("https://github.com")

        elif 'open browser' in query or 'open brave' in query:
            speak("Opening Brave Browser for you, Sir")
            brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
            try:
                subprocess.Popen([brave_path])
            except FileNotFoundError:
                speak("Brave browser not found.")

        elif 'play music' in query or 'play some music' in query:
            speak("Playing music for you, Sir")
            music_dir = r"C:\Users\Admin\Music\Weekend.mp3";
            try:
                songs = os.listdir(music_dir)
                if songs:
                    os.startfile(os.path.join(music_dir, songs[0]))
                else:
                    speak("No songs found in the music folder.")
            except Exception:
                speak("Could not find music directory.")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
            print(f"Time: {strTime}")

        elif 'the date' in query:
            today_date = datetime.datetime.now().strftime("%d/%m/%Y")
            speak(f"Today's date is {today_date}")
            print(f"Date: {today_date}")

        elif 'open code' in query:
            speak("Opening your Python code directory")
            os.startfile("D:\\Sohel Datta\\Aptech\\Python")

        elif 'open movies' in query:
            speak("Opening your movies folder")
            os.startfile("D:\\Sohel Datta\\Video")

        elif 'email to mohit' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "mohit@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry Sir. I am not able to send this email")

        elif 'exit' in query or 'quit' in query or 'stop' in query:
            speak("Goodbye Sir!")
            break
