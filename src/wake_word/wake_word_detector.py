"""
Porcupine Wake Word Detector
Accurate and lightweight on-device detection using Picovoice.
"""

import pvporcupine
from pvrecorder import PvRecorder
import os
import sys

class PorcupineWakeWordDetector:
    """
    Uses Picovoice Porcupine for accurate wake word detection.
    """

    def __init__(self, access_key: str, keyword: str):
    
        print(f"DEBUG: keyword={keyword}")
        print("DEBUG: os.path.isfile(keyword)?", os.path.isfile(keyword))
        print("DEBUG: Current dir:", os.getcwd())
        self.access_key = access_key
        self.keyword = keyword
        if os.path.isfile(keyword):
            print("Loading custom keyword model:", keyword)
            self.porcupine = pvporcupine.create(
                access_key=access_key,
                keyword_paths=[keyword]
            )
        else:
            print("Trying built-in keyword:", keyword)
            self.porcupine = pvporcupine.create(
                access_key=access_key,
                keywords=[keyword]
            )


        self.recorder = PvRecorder(device_index=-1, frame_length=self.porcupine.frame_length)
        print(f"🎤 Porcupine Wake Word Detector initialized ({self.keyword})")

    def start_detection(self, callback):
        """
        Continuously listens for the wake word and calls `callback` when detected.
        """
        print("\n" + "=" * 60)
        print("🎙️  Porcupine Listening for Wake Word")
        print("=" * 60)
        print(f"Wake Word: '{self.keyword.upper()}' (powered by Picovoice)")
        print(f"Status: Listening for activation...\n")

        self.recorder.start()
        try:
            while True:
                pcm = self.recorder.read()
                result = self.porcupine.process(pcm)
                if result >= 0:  # detected
                    print(f"\n🎯 Wake Word Detected: '{self.keyword}'!")
                    callback()
                    print("\n👂 Listening again...\n")

        except KeyboardInterrupt:
            print("\n🛑 Detection stopped by user.")

        finally:
            self.stop_detection()

    def stop_detection(self):
        """Stop the wake word engine."""
        if self.recorder is not None:
            self.recorder.stop()
        if self.porcupine is not None:
            self.porcupine.delete()
        print("🧹 Porcupine resources released.")
