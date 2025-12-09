import pyttsx3
import speech_recognition as sr
def speak_text(text):
    """
    Convert text to speech and play it.
    """
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
def listen_command():
    """
    Listen for a voice command and return recognized text.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for command...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        return command.lower()
    except sr.UnknownValueError:
        return "unrecognized"
