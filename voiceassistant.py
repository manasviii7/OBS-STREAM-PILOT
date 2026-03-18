import speech_recognition as sr
import pyttsx3
from start_recording import start_recording
from stop_recording import stop_recording
from switch_scene import switch_to_scene
from audio_control import mute_mic, unmute_mic

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def say(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 Listening...")
        audio = r.listen(source)
    try:
        return r.recognize_google(audio).lower()
    except:
        return ""

# -------------------------------
# WAKE WORD MODE
# -------------------------------

def wait_for_wake_word():
    say("Voice assistant activated. Say 'Hi Nadia' to begin.")
    while True:
        command = listen()
        if "hi nadia" in command or "hey nadia" in command:
            say("Hello. How may I assist you?")
            return  # exit the wake loop & go to command mode

# -------------------------------
# COMMAND MODE
# -------------------------------

def listen_for_commands():
    while True:
        command = listen()
        print("Command:", command)

        # START RECORDING
        if "start recording" in command:
            say("Starting recording.")
            start_recording()

        # STOP RECORDING
        elif "stop recording" in command:
            say("Stopping recording.")
            stop_recording()

        # MUTE MIC
        elif "mute mic" in command:
            say("Muting your microphone.")
            mute_mic()

        # UNMUTE MIC
        elif "unmute mic" in command:
            say("Unmuting your microphone.")
            unmute_mic()

        # SWITCH SCENE
        elif "switch to" in command:
            scene = command.replace("switch to", "").strip().title()
            say(f"Switching to {scene}.")
            switch_to_scene(scene)

        # UNKNOWN
        else:
            say("I did not understand. Please repeat your command.")

# -------------------------------
# MAIN LOOP
# -------------------------------

if __name__ == "__main__":
    wait_for_wake_word()
    listen_for_commands()
