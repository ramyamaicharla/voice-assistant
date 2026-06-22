from voice_input import listen
from command_processor import process_command
from speaker import speak

def run_assistant():
    speak("Hello! I am your voice assistant. How can I help you?")

    running = True
    while running:
        command = listen()
        if command:
            running = process_command(command)

if __name__ == "__main__":
    run_assistant()
    