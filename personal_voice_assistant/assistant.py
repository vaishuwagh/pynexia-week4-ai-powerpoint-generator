"""Personal Voice Assistant - beginner-friendly command line project."""
import datetime
import webbrowser

try:
    import speech_recognition as sr
except ImportError:
    sr = None

try:
    import pyttsx3
    speaker = pyttsx3.init()
except Exception:
    speaker = None


def speak(message):
    print("Assistant:", message)
    if speaker:
        speaker.say(message)
        speaker.runAndWait()


def listen():
    if sr is None:
        return input("Type your command: ").strip().lower()
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening... speak now.")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        return recognizer.recognize_google(audio).lower()
    except Exception as error:
        speak("I could not understand. Please try again.")
        print("Listening detail:", error)
        return ""


def handle_command(command):
    if not command:
        return True
    if "time" in command:
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))
    elif "date" in command:
        speak("Today is " + datetime.datetime.now().strftime("%d %B %Y"))
    elif "wikipedia" in command or command.startswith("who is") or command.startswith("what is"):
        topic = command.replace("search wikipedia for", "").replace("wikipedia", "").strip()
        try:
            import wikipedia
            speak(wikipedia.summary(topic, sentences=2, auto_suggest=True))
        except ImportError:
            speak("Install the wikipedia package to use this feature.")
        except Exception:
            speak("I could not find a short Wikipedia summary.")
    elif command.startswith("search"):
        query = command.replace("search", "", 1).strip()
        webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))
        speak("I opened a web search for " + query)
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
    elif "weather" in command:
        webbrowser.open("https://www.google.com/search?q=weather+today")
        speak("I opened the latest weather search.")
    elif "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")
    elif "exit" in command or "stop" in command or "goodbye" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I do not know that command yet. Try time, date, weather, search, or open Google.")
    return True


def main():
    speak("Personal voice assistant is ready. Say help, or type a command.")
    running = True
    while running:
        command = listen()
        if command == "help":
            speak("You can ask for time, date, weather, Wikipedia, web search, or open Google and YouTube.")
        else:
            running = handle_command(command)


if __name__ == "__main__":
    main()
