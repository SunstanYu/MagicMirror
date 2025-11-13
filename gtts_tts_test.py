from gtts import gTTS
from playsound import playsound
import os
import time

def gtts_test(text="Hello, this is a gTTS test.", lang="en"):
    start = time.time()
    print("🗣️ Generating speech with gTTS...")
    tts = gTTS(text=text, lang=lang)
    filename = "gtts_test.mp3"
    tts.save(filename)
    end = time.time()

    print(f"✅ Speech saved as {filename}")
    print(f"⚡ Generation time: {end - start:.2f}s")

    print("🔊 Playing audio...")
    playsound(filename)

if __name__ == "__main__":
    gtts_test("Hello! I am your voice assistant. Nice to meet you!")
