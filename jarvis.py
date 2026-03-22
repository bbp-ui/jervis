import pyttsx3
import speech_recognition as sr
import datetime
import os
import tkinter as tk
from threading import Thread
import webbrowser

engine = pyttsx3.init()

engine.setProperty("rate", 170)

def speak(text):
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    engine.setProperty("rate", 170)

    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        status_label.config(text=command)
        return command.lower()
    except:
        return ""


def run_command(command):

    if "time" in command:
        t = datetime.datetime.now().strftime("%H:%M")
        speak("Time is " + t)

    elif "date" in command:
        d = datetime.datetime.now().strftime("%d %B %Y")
        speak(d)

    elif "open chrome" in command:
        try:
            os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
            speak("Opening Chrome")
        except:
            speak("Chrome not found")

    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening notepad")
    

    elif "hello" in command or "hi" in command:
        speak("Hello Bhagyesh, I am Jarvis")

    elif "how are you" in command:
        speak("I am fine")

    elif "exit" in command:
        speak("Goodbye")
        os._exit(0)
            
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
    else:
        speak("I did not understand")


running = False


def ai_loop():
    global running
    speak("Jarvis started")
    while running:
        cmd = listen()
        if cmd:
            run_command(cmd)


def start_ai():
    global running
    running = True
    Thread(target=ai_loop).start()


def stop_ai():
    global running
    running = False
    speak("Stopped")


# UI

root = tk.Tk()
root.title("Jarvis AI Pro")
root.geometry("400x300")
root.configure(bg="black")

title = tk.Label(root, text="JARVIS AI", fg="cyan", bg="black", font=("Arial", 20))
title.pack(pady=10)

status_label = tk.Label(root, text="Ready", fg="white", bg="black", font=("Arial", 12))
status_label.pack(pady=10)

start_btn = tk.Button(root, text="Start", command=start_ai, width=10, bg="green")
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop", command=stop_ai, width=10, bg="red")
stop_btn.pack(pady=5)

root.mainloop()