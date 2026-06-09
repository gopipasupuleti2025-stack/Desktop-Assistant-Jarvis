import datetime
import webbrowser

def speak(text):
    print("Jarvis:", text)

while True:
    command = input("Enter command: ").lower()

    if "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(current_time)

    elif "google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif command == "exit":
        speak("Goodbye")
        break

    else:
        speak("Command not recognized")
