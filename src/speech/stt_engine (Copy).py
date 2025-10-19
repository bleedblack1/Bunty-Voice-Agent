"""Speech-to-Text Engine"""
import speech_recognition as sr
from typing import Optional

class STTEngine:
    def __init__(self, language="en-IN"):
        self.recognizer = sr.Recognizer()
        self.language = language
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        print(f"🎙️  STT Engine initialized (Language: {language})")
    
    def listen_and_convert(self, timeout=3, phrase_time_limit=5) -> Optional[str]:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                print("🔄 Processing speech...")
                text = self.recognizer.recognize_google(audio, language=self.language)
                print(f"✅ Recognized: {text}")
                return text
            except sr.WaitTimeoutError:
                print("⏱️  Timeout: No speech detected")
                return None
            except sr.UnknownValueError:
                print("❌ Could not understand audio")
                return None
            except sr.RequestError as e:
                print(f"❌ Error: {e}")
                return None
    
    def test_microphone(self):
        try:
            with sr.Microphone() as source:
                print("🎤 Testing microphone...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("✅ Microphone is working!")
                return True
        except Exception as e:
            print(f"❌ Microphone test failed: {e}")
            return False
