#!/usr/bin/env python3
"""Main Voice Agent with Wake Word Detection"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.wake_word.wake_word_detector import PorcupineWakeWordDetector
from src.speech.stt_engine import STTEngine
from src.speech.tts_engine import TTSEngine
from src.database.db_manager import DatabaseManager
from src.dialogue.conversation_manager import ConversationManager
from config.settings import DATABASE_URL, WAKE_WORD, STT_LANGUAGE, TTS_RATE
from config.settings import PICOVOICE_ACCESS_KEY


class buntyVoiceAgent:
    def __init__(self):
        print("\n" + "="*60)
        print("🚀 INITIALIZING bunty VOICE AGENT")
        print("="*60 + "\n")
        
        print("1️⃣  Loading wake word detector...")
        
        wake_word_path = "scripts/bunty.ppn" 
        
        self.wake_detector = PorcupineWakeWordDetector(
        access_key = PICOVOICE_ACCESS_KEY,
        keyword = wake_word_path
        )

        
        print("2️⃣  Loading speech recognition...")
        self.stt = STTEngine(model_dir="vosk-model-small-en-in-0.4")
        
        print("3️⃣  Loading text-to-speech...")
        self.tts = TTSEngine(rate=TTS_RATE)
        
        print("4️⃣  Connecting to database...")
        self.db = DatabaseManager(DATABASE_URL)
        items_count = len(self.db.get_all_items())
        print(f"    ✅ {items_count} items in menu")
        
        print("5️⃣  Loading conversation manager...")
        self.conversation = ConversationManager(self.db)
        
        print("\n" + "="*60)
        print("✅ bunty AGENT READY!")
        print("="*60)
    
    def on_wake_word_detected(self):
        print("\n🎙️  Starting conversation...\n")
        
        greeting = self.conversation.start_conversation()
        print(f"🤖 bunty: {greeting}")
        self.tts.speak(greeting, print_text=False)
        
        self.conversation_loop()
    
    def conversation_loop(self):
        max_turns = 15
        
        for turn in range(1, max_turns + 1):
            print(f"\n[Turn {turn}]")
            user_text = self.stt.listen_and_convert(max_seconds=5)    # Use your Vosk engine

            
            if not user_text:
                retry_msg = "I didn't hear you. Could you repeat?"
                print(f"🤖 bunty: {retry_msg}")
                self.tts.speak(retry_msg, print_text=False)
                continue
            
            print(f"👤 You: {user_text}")
            
            response = self.conversation.process_user_input(user_text)
            print(f"🤖 bunty: {response}")
            self.tts.speak(response, print_text=False)
            
            state = self.conversation.state_machine.current_state.value
            if state in ['order_placed', 'cancelled']:
                print("\n" + "="*60)
                print("✅ Conversation complete!")
                print("="*60)
                self.conversation.reset_context()
                break
    
    def run(self):
        print("\n" + "="*60)
        print("🎙️  bunty VOICE ORDERING SYSTEM")
        print("="*60)
        print(f"\n📋 Wake Word: '{WAKE_WORD.upper()}'")
        print("\n💡 How to use:")
        print(f"   1. Say '{WAKE_WORD.title()}' to activate")
        print("   2. Tell me what to order")
        print("   3. Answer questions (quantity, location, payment)")
        print("   4. Confirm your order")
        print("\n⚠️  Press Ctrl+C to exit\n")
        
        try:
            self.wake_detector.start_detection(callback=self.on_wake_word_detected)
        except KeyboardInterrupt:
            print("\n\n" + "="*60)
            print("👋 SHUTTING DOWN")
            print("="*60)
            print("\nThank you! 🎉\n")

if __name__ == "__main__":
    db_check = DatabaseManager(DATABASE_URL)
    items = db_check.get_all_items()
    
    if len(items) == 0:
        print("\n⚠️  Database is empty!")
        print("💡 Run: python scripts/setup_database.py\n")
        sys.exit(1)
    
    agent = buntyVoiceAgent()
    agent.run()
