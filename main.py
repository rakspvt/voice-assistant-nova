import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os
import webbrowser
import requests
import psutil
import pyautogui
import random

listener = sr.Recognizer()

# TEXT TO SPEECH

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

# SPEAK FUNCTION

def talk(text):

    print("Nova:", text)

    engine.stop()
    engine.say(text)
    engine.runAndWait()

# GREETING FUNCTION

def greet():

    hour = datetime.datetime.now().hour

    if hour < 12:
        talk("Good morning")

    elif hour < 18:
        talk("Good afternoon")

    else:
        talk("Good evening")

    talk("I am Nova, your voice assistant")

# TAKE VOICE COMMAND

def take_command():

    command = ""

    try:

        with sr.Microphone() as source:

            print("Listening...")

            listener.adjust_for_ambient_noise(source, duration=1)

            audio = listener.listen(source)

            command = listener.recognize_google(audio)

            command = command.lower()

            if 'nova' in command:

                command = command.replace('nova', '').strip()

    except Exception as e:

        print("Error:", e)

    return command

# KNOWLEDGE BASE FUNCTION

def search_knowledge(query):

    try:

        with open("knowledge.txt", "r") as file:

            data = file.readlines()

        for line in data:

            if query.lower() in line.lower():

                return line

        return "No relevant information found."

    except:

        return "Knowledge base not available."

# MAIN ASSISTANT FUNCTION

def run_assistant():

    command = take_command()

    print("You said:", command)

    # PLAY SONG

    if 'play' in command:

        song = command.replace('play', '').strip()

        if song == "":

            talk("Please tell me the song name")

        else:

            talk("Playing " + song)

            pywhatkit.playonyt(song)

    # TIME

    elif 'time' in command:

        time = datetime.datetime.now().strftime('%I:%M %p')

        talk('Current time is ' + time)

    # DATE

    elif 'date' in command:

        date = datetime.datetime.now().strftime("%d %B %Y")

        talk("Today's date is " + date)

    # DAY

    elif 'day' in command:

        day = datetime.datetime.now().strftime("%A")

        talk("Today is " + day)

    # NAME

    elif 'what is your name' in command or 'who are you' in command:

        talk("My name is Nova. I am your voice assistant.")

    # WIKIPEDIA PERSON SEARCH

    elif 'who is' in command:

        try:

            person = command.replace('who is', '').strip()

            if person == "":

                talk("Please say a person name")

            else:

                info = wikipedia.summary(person, sentences=2)

                print(info)

                talk(info)

        except wikipedia.exceptions.DisambiguationError:

            talk("Multiple results found. Please be more specific.")

        except wikipedia.exceptions.PageError:

            talk("I could not find information about that person.")

        except Exception:

            talk("Unable to fetch information.")

    # KNOWLEDGE BASE QUESTIONS

    elif 'what is' in command:

        topic = command.replace('what is', '').strip()

        result = search_knowledge(topic)

        talk(result)

    # KNOWLEDGE SEARCH

    elif 'tell me about' in command:

        topic = command.replace('tell me about', '').strip()

        result = search_knowledge(topic)

        talk(result)

    # JOKE

    elif 'joke' in command:

        joke = pyjokes.get_joke()

        print(joke)

        talk(joke)

    # MOTIVATIONAL QUOTES

    elif 'motivate me' in command:

        quotes = [
            "Believe in yourself",
            "Success comes with consistency",
            "Keep pushing forward",
            "You are capable of amazing things"
        ]

        talk(random.choice(quotes))

    # SEARCH GOOGLE

    elif 'search' in command:

        query = command.replace('search', '').strip()

        talk('Searching for ' + query)

        webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )

    # OPEN YOUTUBE

    elif 'open youtube' in command:

        talk("Opening YouTube")

        webbrowser.open("https://youtube.com")

    # OPEN GOOGLE

    elif 'open google' in command:

        talk("Opening Google")

        webbrowser.open("https://google.com")

    # OPEN WEBSITE

    elif 'open website' in command:

        talk("Which website should I open?")

        site = take_command()

        webbrowser.open(f"https://{site}.com")

        talk(f"Opening {site}")

    # OPEN CALCULATOR

    elif 'open calculator' in command:

        talk("Opening calculator")

        os.system("calc")

    # CALCULATIONS

    elif 'calculate' in command:

        try:

            expression = command.replace('calculate', '').strip()

            expression = expression.replace('plus', '+')
            expression = expression.replace('minus', '-')
            expression = expression.replace('multiplied by', '*')
            expression = expression.replace('times', '*')
            expression = expression.replace('divided by', '/')

            result = eval(expression)

            talk(f"The answer is {result}")

        except:

            talk("Sorry, I could not calculate that")

    # OPEN NOTEPAD

    elif 'open notepad' in command:

        talk("Opening notepad")

        os.system("notepad")

    # WEATHER

    elif 'weather' in command:

        try:

            city = "Bangalore"

            weather = requests.get(
                f"https://wttr.in/{city}?format=3"
            ).text

            print(weather)

            talk(weather)

        except:

            talk("Unable to fetch weather updates")

    # BATTERY

    elif 'battery' in command:

        battery = psutil.sensors_battery()

        percentage = battery.percent

        talk(f'Battery is at {percentage} percent')

    # NOTES

    elif 'note' in command:

        talk("What should I write?")

        note = take_command()

        with open("notes.txt", "a") as f:

            f.write(note + "\n")

        talk("Note saved successfully")

    # SCREENSHOT

    elif 'screenshot' in command:

        screenshot = pyautogui.screenshot()

        screenshot.save("screenshot.png")

        talk("Screenshot taken successfully")

    # NEWS

    elif 'news' in command:

        talk("Opening Google News")

        webbrowser.open("https://news.google.com")

    # VOLUME CONTROL

    elif 'volume up' in command:

        pyautogui.press("volumeup")

        talk("Volume increased")

    elif 'volume down' in command:

        pyautogui.press("volumedown")

        talk("Volume decreased")

    elif 'mute' in command:

        pyautogui.press("volumemute")

        talk("Volume muted")

    # CAMERA

    elif 'open camera' in command:

        talk("Opening camera")

        os.system("start microsoft.windows.camera:")

    # LOCK COMPUTER

    elif 'lock computer' in command:

        talk("Locking computer")

        os.system("rundll32.exe user32.dll,LockWorkStation")

    # EXIT

    elif 'exit' in command:

        talk("Goodbye!")

        exit()

    # SAFETY COMMANDS

    elif 'shutdown' in command:

        talk("Shutdown command disabled for safety")

    elif 'restart' in command:

        talk("Restart command disabled for safety")

    # UNKNOWN COMMAND

    else:

        if command != "":

            talk("I didn't understand that, please try again")

# START ASSISTANT

greet()

while True:

    run_assistant()