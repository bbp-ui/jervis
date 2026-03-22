import customtkinter as ctk
import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import os
from threading import Thread

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


running = False


def speak(text):
    import pyttsx3

    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")

    engine.setProperty("voice", voices[0].id)
    engine.setProperty("rate", 170)

    print("Jarvis:", text)

    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        status_label.configure(text="Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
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
        speak("Opening youtube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        webbrowser.open("https://google.com")

    elif "open chrome" in command:
        os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

    elif "hello" in command:
        speak("Hello Bhagyesh")

    elif "who are you" in command:
        speak("I am Ironman Jarvis")

    elif "exit" in command:
        speak("Goodbye")
        os._exit(0)

    else:
        speak("Command not found")


def ai_loop():
    global running

    speak("Jarvis started")

    while running:
        cmd = listen()

        if cmd:
            run_command(cmd)


def start_ai():
    global running

    if not running:
        running = True
        Thread(target=ai_loop, daemon=True).start()


def stop_ai():
    global running
    running = False
    speak("Stopped")


app = ctk.CTk()
app.title("IRONMAN JARVIS")
app.geometry("500x450")

title = ctk.CTkLabel(app, text="JARVIS", font=("Arial", 40))
title.pack(pady=20)

status_label = ctk.CTkLabel(app, text="Ready", font=("Arial", 18))
status_label.pack(pady=20)

start_btn = ctk.CTkButton(app, text="START", command=start_ai, width=200)
start_btn.pack(pady=10)

stop_btn = ctk.CTkButton(app, text="STOP", command=stop_ai, width=200)
stop_btn.pack(pady=10)

info = ctk.CTkLabel(
    app,
    text="Say: hello / open youtube / time / open chrome",
)
info.pack(pady=20)

app.mainloop()