"""
Speech-to-Text Engine using Vosk (fully offline, very fast)
"""
from vosk import Model, KaldiRecognizer
import pyaudio
import json
import os

class STTEngine:
    def __init__(self, model_dir="vosk-model-small-en-in-0.4"):
        # Confirm model exists
        if not os.path.exists(model_dir):
            raise FileNotFoundError(f"Vosk model not found at: {model_dir}")
        print(f"🎤 Loading Vosk model from: {model_dir}")
        self.model = Model(model_dir)
        self.recognizer = None  # KaldiRecognizer created per session

        # Audio configuration
        self.sample_rate = 16000
        self.chunk = 4096

    def listen_and_convert(self, max_seconds=5) -> str:
        """Listen from mic and return recognized text"""
        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paInt16,
                        channels=1,
                        rate=self.sample_rate,
                        input=True,
                        frames_per_buffer=self.chunk)
        stream.start_stream()
        self.recognizer = KaldiRecognizer(self.model, self.sample_rate)

        print(f"🎙️  Listening (up to {max_seconds}s)... Speak now!")

        frames = []
        text_result = ""

        for _ in range(0, int(self.sample_rate / self.chunk * max_seconds)):
            data = stream.read(self.chunk, exception_on_overflow=False)
            frames.append(data)
            if self.recognizer.AcceptWaveform(data):
                result = self.recognizer.Result()
                text = json.loads(result).get("text", "")
                text_result += text + " "
                break  # Stop after first phrase is recognized

        else:  # If loop completes without early break (timeout)
            partial = self.recognizer.FinalResult()
            text_result += json.loads(partial).get("text", "")

        stream.stop_stream()
        stream.close()
        p.terminate()

        final_text = text_result.strip()
        print(f"✅ Recognized: '{final_text}'")
        return final_text or None

    def test_microphone(self):
        try:
            p = pyaudio.PyAudio()
            devs = [p.get_device_info_by_index(i) for i in range(p.get_device_count())]
            print("Available input devices:")
            for d in devs:
                if d.get('maxInputChannels', 0) > 0:
                    print(f"  • {d['name']}")
            return True
        except Exception as e:
            print(f"Microphone test failed: {e}")
            return False

