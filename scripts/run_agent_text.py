#!/usr/bin/env python3
"""Text-Based Agent (No Microphone Needed)"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.speech.tts_engine import TTSEngine
from src.database.db_manager import DatabaseManager
from src.dialogue.conversation_manager import ConversationManager
from config.settings import DATABASE_URL

class ChhotuAgentText:
    def __init__(self):
        print("\n" + "="*60)
        print("🚀 CHHOTU AGENT (TEXT MODE)")
        print("="*60 + "\n")
        
        self.tts = TTSEngine(rate=150)
        self.db = DatabaseManager(DATABASE_URL)
        self.conversation = ConversationManager(self.db)
        
        print(f"✅ Ready! ({len(self.db.get_all_items())} items in menu)")
    
    def run(self):
        print("\n💡 Type your responses instead of speaking")
        print("   Type 'quit' to exit\n")
        
        try:
            while True:
                cmd = input("\nType 'start' to begin (or 'quit'): ").strip().lower()
                
                if cmd == 'quit':
                    print("\n👋 Goodbye!")
                    break
                
                if cmd == 'start':
                    self.conversation_loop()
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
    
    def conversation_loop(self):
        print("\n" + "="*60)
        greeting = self.conversation.start_conversation()
        self._speak(greeting)
        
        for turn in range(15):
            user_text = input("\n👤 You: ").strip()
            
            if not user_text:
                self._speak("Please type something.")
                continue
            
            response = self.conversation.process_user_input(user_text)
            self._speak(response)
            
            state = self.conversation.state_machine.current_state.value
            if state in ['order_placed', 'cancelled']:
                print("\n" + "="*60)
                print("✅ Done!")
                print("="*60)
                self.conversation.reset_context()
                break
    
    def _speak(self, text):
        print(f"\n🤖 Chhotu: {text}")
        self.tts.speak(text, print_text=False)

if __name__ == "__main__":
    db_check = DatabaseManager(DATABASE_URL)
    if len(db_check.get_all_items()) == 0:
        print("\n⚠️  Database is empty!")
        print("💡 Run: python scripts/setup_database.py\n")
        sys.exit(1)
    
    agent = ChhotuAgentText()
    agent.run()
