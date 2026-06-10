import speech_recognition as sr

print("Microphone Test Starting...")

r = sr.Recognizer()

try:
    with sr.Microphone(device_index=1) as source:
        print("Speak now...")
        r.adjust_for_ambient_noise(source, duration=1)

        audio = r.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    print("Voice received!")

    text = r.recognize_google(audio)
    print("You said:", text)

except sr.WaitTimeoutError:
    print("No speech detected within 5 seconds.")

except sr.UnknownValueError:
    print("Could not understand the audio.")

except sr.RequestError as e:
    print("Google Speech Recognition service error:", e)

except Exception as e:
    print("Error:", e)