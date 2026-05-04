import os

VOICE = "en-US-ChristopherNeural"
PITCH = "-25Hz"
RATE = "-10%"

def speak(text):
    try:
        os.system(f'edge-tts --voice "{VOICE}" --pitch="{PITCH}" --rate="{RATE}" --text "{text}" --write-media /sdcard/sprizen/temp/raw.mp3')
        os.system('ffmpeg -i /sdcard/sprizen/temp/raw.mp3 -af "aecho=0.8:0.9:60:0.4,bass=g=8" /sdcard/sprizen/temp/speech.mp3 -y')
        os.system('mpv /sdcard/sprizen/temp/speech.mp3')
        print(f"🔊 Sprizen: {text}")
    except Exception as e:
        print(f"Voice error: {e}")

if __name__ == "__main__":
    speak("I am Sprizen. Your AI. Your weapon. Ready to serve, Zaid.")
