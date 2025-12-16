import pyttsx3

engine = pyttsx3.init('sapi5')

engine.say(
    "Hello sunny. "
    "How are you? "
    "You are good to work!..."
    "Nice to meet you"
)

engine.runAndWait()


