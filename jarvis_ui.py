import customtkinter as ctk
import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import os
from threading import Thread

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        status_label.configure(text="Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        status_label.configure(text=command)
        return command.lower()

    except:
        return ""


def run_command(command):

    if "time" in command:
        speak(datetime.datetime.now().strftime("%H:%M"))

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "open chrome" in command:
        os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

    elif "hello" in command:
        speak("Hello Bhagyesh")

    elif "exit" in command:
        speak("Goodbye")
        os._exit(0)

    else:
        speak("Command not found")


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


app = ctk.CTk()
app.title("JARVIS AI")
app.geometry("500x400")


title = ctk.CTkLabel(app, text="JARVIS", font=("Arial", 30))
title.pack(pady=20)


status_label = ctk.CTkLabel(app, text="Ready", font=("Arial", 15))
status_label.pack(pady=20)


start_btn = ctk.CTkButton(app, text="START", command=start_ai)
start_btn.pack(pady=10)


stop_btn = ctk.CTkButton(app, text="STOP", command=stop_ai)
stop_btn.pack(pady=10)


app.mainloop()