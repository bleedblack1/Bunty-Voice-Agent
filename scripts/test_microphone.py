#!/usr/bin/env python3
"""Test Microphone"""
import pyaudio
import numpy as np

def test_microphone():
    p = pyaudio.PyAudio()
    
    print("\n🎤 AVAILABLE AUDIO DEVICES:")
    print("="*60)
    
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            print(f"📍 Device {i}: {info['name']}")
    
    print("="*60)
    print("\n🔊 Testing microphone (3 seconds)...\n")
    
    try:
        stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000,
                       input=True, frames_per_buffer=1024)
        
        print("🔴 RECORDING... (speak now!)")
        
        frames = []
        for _ in range(0, int(16000 / 1024 * 3)):
            data = stream.read(1024)
            frames.append(np.frombuffer(data, dtype=np.int16))
        
        print("✅ Recording complete!")
        
        audio_data = np.concatenate(frames)
        audio_level = np.abs(audio_data).mean()
        
        print(f"\n📊 Audio level: {audio_level:.2f}")
        
        if audio_level > 100:
            print("✅ Good audio detected!")
        else:
            print("⚠️  Audio seems low. Speak louder or check mic.")
        
        print("\n✅ Microphone works!\n")
        
        stream.stop_stream()
        stream.close()
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        p.terminate()
    
    return True

if __name__ == "__main__":
    test_microphone()
