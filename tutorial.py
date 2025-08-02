# Simple speech-to-text in Python using built-in speech recognition
import speech_recognition as sr
print("🎤 Speak something... I'm listening.")

# Initialize recognizer
recognizer = sr.Recognizer()

# Use microphone as the source
with sr.Microphone() as source:
    audio = recognizer.listen(source)

# Try recognizing speech using Google Web Speech API
try:
    text = recognizer.recognize_google(audio)
    print("📝 You said:", text)
except:
    print("❌ Sorry, I couldn't understand that.")
