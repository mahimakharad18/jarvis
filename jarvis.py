# # # # import pyttsx3
# # # # import speech_recognition as sr
# # # # import wikipedia
# # # # import pywhatkit
# # # # from datetime import datetime

# # # # engine = pyttsx3.init()

# # # # def speak(text):
# # # #     print("Jarvis:", text)
# # # #     engine.say(text)
# # # #     engine.runAndWait()

# # # # def take_command():
# # # #     listener = sr.Recognizer()

# # # #     with sr.Microphone() as source:
# # # #         print("Listening...")
# # # #         listener.adjust_for_ambient_noise(source)
# # # #         voice = listener.listen(source)

# # # #     try:
# # # #         command = listener.recognize_google(voice)
# # # #         command = command.lower()
# # # #         print("You said:", command)
# # # #         return command
# # # #     except:
# # # #         return ""

# # # # speak("Hello, I am Jarvis. How can I help you?")

# # # # while True:
# # # #     command = take_command()

# # # #     if "time" in command:
# # # #         current_time = datetime.now().strftime("%I:%M %p")
# # # #         speak("Current time is " + current_time)

# # # #     elif "who is" in command:
# # # #         person = command.replace("who is", "")
# # # #         info = wikipedia.summary(person, sentences=2)
# # # #         speak(info)

# # # #     elif "play" in command:
# # # #         song = command.replace("play", "")
# # # #         speak("Playing " + song)
# # # #         pywhatkit.playonyt(song)

# # # #     elif "exit" in command or "stop" in command:
# # # #         speak("Goodbye!")
# # # #         break

# # # #     elif command != "":
# # # #         speak("Sorry, I did not understand.")

# # # # import speech_recognition as sr

# # # # for index, name in enumerate(sr.Microphone.list_microphone_names()):
# # # #     print(index, name)

# # # # import speech_recognition as sr

# # # # r = sr.Recognizer()

# # # # import speech_recognition as sr

# # # # r = sr.Recognizer()

# # # # with sr.Microphone(device_index=1) as source:
# # # #     print("Speak now...")
# # # #     r.adjust_for_ambient_noise(source, duration=1)
# # # #     audio = r.listen(source, timeout=5)

# # # # print("Voice received!")
# # # # print(r.recognize_google(audio))
# # # #     print("Speak now...")
# # # #     r.adjust_for_ambient_noise(source, duration=1)
# # # #     audio = r.listen(source, timeout=5)

# # # # print("Voice received!")
# # # # print(r.recognize_google(audio))

# # # import speech_recognition as sr

# # # r = sr.Recognizer()

# # # try:
# # #     with sr.Microphone(device_index=1) as source:
# # #         print("Speak now...")
# # #         r.adjust_for_ambient_noise(source, duration=1)
# # #         audio = r.listen(source, timeout=5, phrase_time_limit=5)

# # #     print("Voice received!")

# # #     text = r.recognize_google(audio)
# # #     print("You said:", text)

# # # except sr.WaitTimeoutError:
# # #     print("No speech detected within 5 seconds.")

# # # except sr.UnknownValueError:
# # #     print("Could not understand the audio.")

# # # except sr.RequestError as e:
# # #     print("Google Speech Recognition service error:", e)

# # # except Exception as e:
# # #     print("Error:", e)

# # import webbrowser
# # import wikipedia
# # from datetime import datetime

# # # Time
# # if "time" in command:
# #     current_time = datetime.now().strftime("%I:%M %p")
# #     speak("Current time is " + current_time)

# # # Open Google
# # elif "open google" in command:
# #     speak("Opening Google")
# #     webbrowser.open("https://www.google.com")

# # # Wikipedia Search
# # elif "who is" in command:
# #     person = command.replace("who is", "")
# #     info = wikipedia.summary(person, sentences=2)
# #     speak(info)

# # # Play Song
# # elif "play" in command:
# #     song = command.replace("play", "")
# #     speak("Playing " + song)
# #     pywhatkit.playonyt(song)

# # # Exit
# # elif "exit" in command or "stop" in command:
# #     speak("Goodbye!")
# #     break

# import speech_recognition as sr
# import pyttsx3
# import datetime
# import webbrowser
# import wikipedia

# # Initialize voice engine
# engine = pyttsx3.init()
# engine.setProperty('rate', 170)

# def speak(text):
#     print("Jarvis:", text)
#     engine.say(text)
#     engine.runAndWait()

# def take_command():
#     r = sr.Recognizer()

#     with sr.Microphone() as source:
#         print("\nListening...")
#         r.adjust_for_ambient_noise(source, duration=1)
#         audio = r.listen(source)

#     try:
#         print("Recognizing...")
#         query = r.recognize_google(audio, language='en-in')
#         print("You said:", query)
#         return query.lower()

#     except sr.UnknownValueError:
#         speak("I didn't understand that.")
#         return ""
#     except sr.RequestError:
#         speak("Network error.")
#         return ""
#     except Exception as e:
#         print("Error:", e)
#         return ""

# def wish_me():
#     hour = int(datetime.datetime.now().hour)

#     if hour < 12:
#         speak("Good morning!")
#     elif hour < 18:
#         speak("Good afternoon!")
#     else:
#         speak("Good evening!")

#     speak("I am Jarvis. How can I help you?")

# def run_jarvis():
#     wish_me()

#     while True:
#         query = take_command()

#         if query == "":
#             continue

#         # Exit command
#         if "stop" in query or "exit" in query or "quit" in query:
#             speak("Goodbye!")
#             break

#         # Open YouTube
#         elif "youtube" in query:
#             speak("Opening YouTube")
#             webbrowser.open("https://youtube.com")

#         # Open Google
#         elif "google" in query:
#             speak("Opening Google")
#             webbrowser.open("https://google.com")

#         # Tell time
#         elif "time" in query:
#             time = datetime.datetime.now().strftime("%I:%M %p")
#             speak(f"Current time is {time}")

#         # Wikipedia search
#         elif "search" in query or "who is" in query:
#             speak("Searching Wikipedia...")
#             try:
#                 query = query.replace("search", "").replace("who is", "")
#                 result = wikipedia.summary(query, sentences=2)
#                 speak(result)
#             except:
#                 speak("No results found.")

#         # Default fallback
#         else:
#             speak("I can open apps, search, or tell time. Try again.")

# if __name__ == "__main__":
#     run_jarvis()

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia

engine = pyttsx3.init()
engine.setProperty('rate', 165)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Adjusting noise...")
        r.adjust_for_ambient_noise(source, duration=2)
        r.energy_threshold = 300

        print("🎧 Listening...")
        audio = r.listen(source, timeout=6, phrase_time_limit=6)

    try:
        print("🧠 Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        query = query.lower().strip()

        print("👉 Raw Command:", query)

        return query

    except sr.WaitTimeoutError:
        speak("Timeout, no voice detected.")
        return ""

    except sr.UnknownValueError:
        speak("I could not understand.")
        return ""

    except sr.RequestError:
        speak("Internet problem.")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""

def wish_me():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("Jarvis is ready")

def run_jarvis():
    wish_me()

    while True:
        query = take_command()

        if not query:
            continue

        # EXIT
        if "stop" in query or "exit" in query or "quit" in query:
            speak("Shutting down")
            break

        # OPEN YOUTUBE
        elif "youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        # OPEN GOOGLE
        elif "google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        # TIME
        elif "time" in query:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Time is {time}")

        # WIKIPEDIA
        elif "who is" in query or "search" in query:
            speak("Searching Wikipedia")
            try:
                query = query.replace("who is", "").replace("search", "")
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("No results found")

        else:
            speak("Command not recognized")

if __name__ == "__main__":
    run_jarvis()