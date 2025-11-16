import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import os
import sys
import time
import ctypes
import psutil
from datetime import datetime

# ------------------ Text to Speech Setup ------------------
engine = pyttsx3.init()
engine.setProperty('rate', 160)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ------------------ Voice Input (Without PyAudio) ------------------
recognizer = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text.lower()

    except:
        return ""

# ------------------ App Open Paths ------------------
APP_PATHS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "vs code": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "vscode": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "whatsapp": r"C:\Users\%USERNAME%\AppData\Local\WhatsApp\WhatsApp.exe",
    "files": r"C:\Windows\explorer.exe",
    "file explorer": r"C:\Windows\explorer.exe",
    "settings": r"C:\Windows\System32\control.exe",
    "notepad": r"C:\Windows\System32\notepad.exe",
    "calculator": r"C:\Windows\System32\calc.exe",
}

# ------------------ App Opening ------------------
def open_app(cmd):
    for key in APP_PATHS:
        if key in cmd:
            path = os.path.expandvars(APP_PATHS[key])
            if os.path.exists(path):
                subprocess.Popen([path])
                speak(f"Opening {key}")
                return
            else:
                speak(f"{key} path not found on your laptop.")
                return

    speak("I don’t know that app yet, but you can add more paths in code.")

# ------------------ Website Opening ------------------
def open_website(cmd):
    if "google" in cmd:
        webbrowser.open("https://google.com")
        speak("Opening Google")
    
    elif " GPT" in cmd:
        webbrowser.open("https://chatgpt.com")
        speak("Opening GPT")

    elif "youtube" in cmd:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
   

    else:
        query = cmd.replace("open", "").strip()
        if query:
            webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))
            speak(f"Searching for {query}")
        else:
            speak("Please tell me what website to open.")

# ------------------ Time ------------------
def tell_time():
    now = datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}")

# ------------------ Shutdown ------------------
def shutdown_pc():
    speak("Shutting down your PC in 5 seconds.")
    os.system("shutdown /s /t 5")

# ------------------ Restart ------------------
def restart_pc():
    speak("Restarting your PC in 5 seconds.")
    os.system("shutdown /r /t 5")

# ------------------ Lock PC ------------------
def lock_pc():
    speak("Locking your computer.")
    ctypes.windll.user32.LockWorkStation()

# ------------------ Sleep PC ------------------
def sleep_pc():
    speak("Putting your PC to sleep.")
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

# ------------------ Volume Up ------------------
def volume_up():
    speak("Increasing volume.")
    for _ in range(5):
        ctypes.windll.user32.keybd_event(0xAF, 0, 0, 0)

# ------------------ Volume Down ------------------
def volume_down():
    speak("Decreasing volume.")
    for _ in range(5):
        ctypes.windll.user32.keybd_event(0xAE, 0, 0, 0)

# ------------------ Mute / Unmute ------------------
def volume_mute():
    speak("Toggling mute.")
    ctypes.windll.user32.keybd_event(0xAD, 0, 0, 0)

# ------------------ Battery Percentage ------------------
def check_battery():
    battery = psutil.sensors_battery()
    percent = battery.percent
    speak(f"Your battery is at {percent} percent.")

# ------------------ Main Command Processing ------------------
def process_command(cmd):
    if not cmd:
        return

    if "open" in cmd:
        if "google" in cmd or "youtube" in cmd or "website" in cmd:
            open_website(cmd)
        else:
            open_app(cmd)

    elif "time" in cmd:
        tell_time()

    elif "shutdown" in cmd or "power off" in cmd or "shut down" in cmd:
        shutdown_pc()

    elif "restart" in cmd or "re start" in cmd:
        restart_pc()

    elif "lock" in cmd or "lock pc" in cmd or "lock computer" in cmd:
        lock_pc()

    elif "sleep" in cmd or "sleep mode" in cmd:
        sleep_pc()

    elif "volume up" in cmd or "increase volume" in cmd:
        volume_up()

    elif "volume down" in cmd or "decrease volume" in cmd:
        volume_down()

    elif "mute" in cmd or "unmute" in cmd:
        volume_mute()

    elif "battery" in cmd or "battery percentage" in cmd:
        check_battery()

    elif "your name" in cmd:
        speak("I am Jarvis, your AI assistant.")
    
    elif " i am selfish or not" in cmd:
        speak("no sir, your not selfish.")

    elif "my name" in cmd:
        speak("Mustaqeem patel")

    elif "who i am" in cmd:
        speak("your souri's best test test test testest friend")

    elif "tell me about myself" in cmd:
        speak("Patel saab, my boss.")

    elif any(word in cmd for word in ["exit", "tata bye bye", "quit", "bye", "stop"]):
        speak("Goodbye patel saab.")
        sys.exit()

    else:
        webbrowser.open("https://www.google.com/search?q=" + cmd.replace(" ", "+"))
        speak("Here is what I found for " + cmd)

# ------------------ Main Loop ------------------
def main():
    speak("Jarvis here. How can I help you patel saab.")

    while True:
        cmd = listen()
        process_command(cmd)

if __name__ == "__main__":
    main()
