"""Text-to-Speech Engine"""
import pyttsx3

class TTSEngine:
    def __init__(self, rate=150, volume=0.9):
        self.engine = pyttsx3.init()
        self.rate = rate
        self.volume = volume
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
        
        # Try to set female voice
        try:
            voices = self.engine.getProperty('voices')
            if len(voices) > 1:
                self.engine.setProperty('voice', voices[1].id)
        except:
            pass
        
        print(f"🔊 TTS Engine initialized (Rate: {rate} WPM)")
    
    def speak(self, text, print_text=True):
        if print_text:
            print(f"🔊 [bunty]: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"❌ TTS Error: {e}")
    
    def stop(self):
        try:
            self.engine.stop()
        except:
            pass
    
    def set_rate(self, rate):
        self.rate = rate
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        self.volume = max(0.0, min(1.0, volume))
        self.engine.setProperty('volume', self.volume)
