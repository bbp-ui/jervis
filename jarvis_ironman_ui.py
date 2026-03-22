import tkinter as tk
import math
import pyttsx3
import speech_recognition as sr
import threading

running = False


def speak(text):
    import pyttsx3
    engine = pyttsx3.init("sapi5")
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        status.config(text="Listening...")
        audio = r.listen(source)

    try:
        cmd = r.recognize_google(audio)
        status.config(text=cmd)
        return cmd.lower()

    except:
        return ""


def run_command(cmd):

    if "hello" in cmd:
        speak("Hello Bhagyesh")

    elif "time" in cmd:
        import datetime
        speak(datetime.datetime.now().strftime("%H:%M"))

    elif "exit" in cmd:
        speak("Goodbye")
        root.destroy()


def loop():

    global running

    speak("Jarvis started")

    while running:
        cmd = listen()

        if cmd:
            run_command(cmd)


def start():
    global running
    running = True
    threading.Thread(target=loop).start()


def stop():
    global running
    running = False
    speak("Stopped")


# UI

root = tk.Tk()
root.title("IRONMAN JARVIS")
root.geometry("600x600")
root.configure(bg="black")


canvas = tk.Canvas(root, width=600, height=600, bg="black", highlightthickness=0)
canvas.pack()


angle = 0


def animate():
    global angle

    canvas.delete("all")

    x = 300
    y = 300
    r = 150

    for i in range(0, 360, 30):
        a = math.radians(i + angle)
        x1 = x + r * math.cos(a)
        y1 = y + r * math.sin(a)

        canvas.create_oval(x1, y1, x1 + 10, y1 + 10, fill="cyan")

    canvas.create_text(
        300,
        300,
        text="JARVIS",
        fill="cyan",
        font=("Arial", 30)
    )

    angle += 5

    root.after(50, animate)


status = tk.Label(
    root,
    text="Ready",
    fg="cyan",
    bg="black",
    font=("Arial", 15)
)
status.place(x=260, y=520)


start_btn = tk.Button(root, text="START", command=start)
start_btn.place(x=200, y=560)

stop_btn = tk.Button(root, text="STOP", command=stop)
stop_btn.place(x=320, y=560)


animate()

root.mainloop()