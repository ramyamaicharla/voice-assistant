import speech_recognition as sr
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import tempfile
import os

def listen():
    print("Listening... Speak now!")
    
    duration = 5      # seconds to record
    sample_rate = 44100
    
    # Record audio
    audio_data = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
    )
    sd.wait()  # Wait until recording is done
    
    # Save to temp file
    temp_file = tempfile.mktemp(suffix=".wav")
    wav.write(temp_file, sample_rate, audio_data)
    
    # Recognize speech
    recognizer = sr.Recognizer()
    with sr.AudioFile(temp_file) as source:
        audio = recognizer.record(source)
    
    os.remove(temp_file)
    
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Could not understand")
        return ""
    except sr.RequestError:
        print("Internet error")
        return ""