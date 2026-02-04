import speech_recognition as sr
from gtts import gTTS  
import os
import time
import random
import webbrowser
import playsound  

r = sr.Recognizer()

def record_audio(ask=False):
    with sr.Microphone() as source:
        if ask:
            alia_speaks(ask)
        print("Listening...")
        r.adjust_for_ambient_noise(source) 
        audio = r.listen(source)
        voice_data = ""
        try:
            voice_data = r.recognize_google(audio)
        except sr.UnknownValueError:
            alia_speaks("Sorry, I didn't get that.")
        except sr.RequestError:
            alia_speaks("Sorry, my speech service is down.")
        return voice_data

def respond(voice_data):
    if "what is your name" in voice_data:
        alia_speaks("My name is Alia")
    elif "what time" in voice_data:
        alia_speaks(time.ctime())     
    elif "search" in voice_data:
        search = record_audio("What do you want to search for?") 
        url = "https://google.com/search?q=" + search
        webbrowser.open(url)
        print("Here is what I found for " + search) 
    elif "find location" in voice_data:
        location = record_audio("What location?")
        url = "https://google.nl" + location + "/&amp;"
        webbrowser.open(url)
        alia_speaks("Here is the location of " + location)

def alia_speaks(audio_string):
    
    tts = gTTS(text=audio_string, lang="en",tld="ca")
    res = random.randint(1, 1000000)
    audio_file = f"audio-{res}.mp3"
    tts.save(audio_file)
    playsound.playsound(audio_file)
    print(audio_string)
    os.remove(audio_file)

# Main Execution
time.sleep(1)
alia_speaks("How can I help you?")
while True:
    voice_data = record_audio()
    if voice_data:
        respond(voice_data.lower())
