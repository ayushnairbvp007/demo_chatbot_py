import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import smtplib

#i polished the code 
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

name=input("Enter your name:")
def wishMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak(f"Good morning {name}")
    elif hour < 18:
        speak(f"Good afternoon {name}")
    else:
        speak(f"Good evening {name}")
#was creating a voice recognizedproject but couldnt support microphone in my pc

def takeCommand():
    query = input("Type your command: ")
    return query.lower()
if __name__ == "__main__":
    speak(f"I am Lotus, your AI assistant nice to meet you {name}")
    wishMe()

    while True:
        query = takeCommand()
#i was building voice mode but had to create chat bot
#v wiki s a problem 
        if "wikipedia" in query:
            speak("Searching Wikipedia")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=5)
            speak("According to Wikipedia")
            print(results)
            speak(results)
# time has a problem 
        elif "time" in query:
          print("TIME BLOCK HIT")   
          time = datetime.datetime.now().strftime("%H:%M:%S")
          speak(f"The time is {time}")
        elif 'open code' in query:
            codePath="C:\\Users\\Admin\\AppData\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)
        elif 'movie' in query:
            moviepath="H:\\Backup 4 Mar 25\\Desktop\\movie\\ninja.mp4"
            os.startfile(moviepath)

        elif "exit" in query or "quit" in query:
            speak("Goodbye")
            break

        #as you type open the website only name it will open it so not required to store data 
        # like youtube etc but t may get complicated when typing
        elif query.startswith("open "):
            site = query.replace("open ", "").strip().replace(" ", "")
            url = f"{site}.com"
            speak(f"Opening {site}")
            webbrowser.open(url)