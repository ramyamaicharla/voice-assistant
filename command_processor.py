from web_search import google_search
from speaker import speak
import webbrowser
from datetime import datetime

def process_command(command):

    if "search for" in command:
        query = command.replace("search for", "").strip()
        speak(f"Searching for {query}")
        google_search(query)

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "what time" in command or "current time" in command:
        time = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye! Have a nice day!")
        return False

    else:
        speak("Sorry, I did not understand. Please try again.")

    return True