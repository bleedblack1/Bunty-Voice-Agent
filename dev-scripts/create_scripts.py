#!/usr/bin/env python3
"""
Create All Script Files
Generates all utility scripts for the project
"""

from pathlib import Path

def write_file(filepath, content):
    """Write content to file"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)
    # Make script executable
    filepath.chmod(0o755)
    print(f"✅ Created: {filepath}")

def main():
    root = Path.cwd()
    
    print("\n" + "="*70)
    print("📝 CREATING ALL SCRIPT FILES")
    print("="*70 + "\n")
    
    # =====================================================================
    # SETUP DATABASE SCRIPT
    # =====================================================================
    
    setup_db = '''#!/usr/bin/env python3
"""Setup Database with Default Items"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database.db_manager import DatabaseManager
from config.settings import DATABASE_URL

def setup_sample_data():
    print("\\n" + "="*60)
    print("🗄️  CHHOTU DATABASE SETUP")
    print("="*60 + "\\n")
    
    db = DatabaseManager(DATABASE_URL)
    print("✅ Database connected\\n")
    
    items = [
        ("pizza", 299.0, "Delicious cheese pizza", "food", 50),
        ("burger", 149.0, "Veg burger with fries", "food", 100),
        ("pasta", 199.0, "Italian pasta", "food", 75),
        ("coffee", 99.0, "Hot filter coffee", "beverage", 200),
        ("tea", 49.0, "Masala chai", "beverage", 200),
        ("sandwich", 129.0, "Grilled sandwich", "food", 80),
        ("biryani", 249.0, "Chicken biryani", "food", 60),
        ("dosa", 89.0, "South Indian dosa", "food", 100),
        ("samosa", 39.0, "Potato samosa", "snack", 150),
        ("juice", 89.0, "Fresh juice", "beverage", 150),
    ]
    
    print("📦 Adding items...")
    added, skipped = 0, 0
    
    for name, price, desc, cat, stock in items:
        try:
            db.add_item(name, price, desc, cat, stock)
            print(f"✅ {name:<15} ₹{price:<7.0f}")
            added += 1
        except:
            print(f"⚠️  {name:<15} (exists)")
            skipped += 1
    
    print(f"\\n📊 Added: {added}, Skipped: {skipped}")
    print(f"📦 Total: {len(db.get_all_items())} items\\n")
    print("="*60)
    print("✅ Database ready!")
    print("="*60 + "\\n")

if __name__ == "__main__":
    setup_sample_data()
'''
    
    # =====================================================================
    # CHECK DATABASE SCRIPT
    # =====================================================================
    
    check_db = '''#!/usr/bin/env python3
"""Check Database Contents"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database.db_manager import DatabaseManager
from config.settings import DATABASE_URL, DATA_DIR

def check_database():
    db_file = DATA_DIR / "items_database.db"
    
    if not db_file.exists():
        print("❌ Database not found!")
        print("💡 Run: python scripts/setup_database.py")
        return
    
    print("\\n" + "="*60)
    print("📊 DATABASE STATUS")
    print("="*60 + "\\n")
    
    db = DatabaseManager(DATABASE_URL)
    items = db.get_all_items()
    
    print(f"📦 Total items: {len(items)}\\n")
    
    if items:
        print(f"{'Name':<20} {'Price':<10} {'Category':<12} {'Stock'}")
        print("-"*60)
        for item in sorted(items, key=lambda x: x.category):
            status = "✅" if item.available else "❌"
            print(f"{item.name:<20} ₹{item.price:<9.0f} {item.category:<12} {item.stock_quantity} {status}")
        print("-"*60)
    
    orders = db.get_all_orders(limit=5)
    if orders:
        print(f"\\n📦 Recent orders: {len(orders)}")
        for order in orders:
            print(f"  • {order.order_number} - {order.status} - ₹{order.final_amount}")
    
    print("\\n" + "="*60)
    print("✅ Database is ready!")
    print("="*60 + "\\n")

if __name__ == "__main__":
    check_database()
'''
    
    # =====================================================================
    # TEXT MODE AGENT
    # =====================================================================
    
    text_agent = '''#!/usr/bin/env python3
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
        print("\\n" + "="*60)
        print("🚀 CHHOTU AGENT (TEXT MODE)")
        print("="*60 + "\\n")
        
        self.tts = TTSEngine(rate=150)
        self.db = DatabaseManager(DATABASE_URL)
        self.conversation = ConversationManager(self.db)
        
        print(f"✅ Ready! ({len(self.db.get_all_items())} items in menu)")
    
    def run(self):
        print("\\n💡 Type your responses instead of speaking")
        print("   Type 'quit' to exit\\n")
        
        try:
            while True:
                cmd = input("\\nType 'start' to begin (or 'quit'): ").strip().lower()
                
                if cmd == 'quit':
                    print("\\n👋 Goodbye!")
                    break
                
                if cmd == 'start':
                    self.conversation_loop()
        
        except KeyboardInterrupt:
            print("\\n\\n👋 Goodbye!")
    
    def conversation_loop(self):
        print("\\n" + "="*60)
        greeting = self.conversation.start_conversation()
        self._speak(greeting)
        
        for turn in range(15):
            user_text = input("\\n👤 You: ").strip()
            
            if not user_text:
                self._speak("Please type something.")
                continue
            
            response = self.conversation.process_user_input(user_text)
            self._speak(response)
            
            state = self.conversation.state_machine.current_state.value
            if state in ['order_placed', 'cancelled']:
                print("\\n" + "="*60)
                print("✅ Done!")
                print("="*60)
                self.conversation.reset_context()
                break
    
    def _speak(self, text):
        print(f"\\n🤖 Chhotu: {text}")
        self.tts.speak(text, print_text=False)

if __name__ == "__main__":
    db_check = DatabaseManager(DATABASE_URL)
    if len(db_check.get_all_items()) == 0:
        print("\\n⚠️  Database is empty!")
        print("💡 Run: python scripts/setup_database.py\\n")
        sys.exit(1)
    
    agent = ChhotuAgentText()
    agent.run()
'''
    
    # =====================================================================
    # MAIN VOICE AGENT WITH WAKE WORD
    # =====================================================================
    
    main_agent = '''#!/usr/bin/env python3
"""Main Voice Agent with Wake Word Detection"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.wake_word.wake_word_detector import SimpleWakeWordDetector
from src.speech.stt_engine import STTEngine
from src.speech.tts_engine import TTSEngine
from src.database.db_manager import DatabaseManager
from src.dialogue.conversation_manager import ConversationManager
from config.settings import DATABASE_URL, WAKE_WORD, STT_LANGUAGE, TTS_RATE

class ChhotuVoiceAgent:
    def __init__(self):
        print("\\n" + "="*60)
        print("🚀 INITIALIZING CHHOTU VOICE AGENT")
        print("="*60 + "\\n")
        
        print("1️⃣  Loading wake word detector...")
        self.wake_detector = SimpleWakeWordDetector(wake_word=WAKE_WORD)
        
        print("2️⃣  Loading speech recognition...")
        self.stt = STTEngine(language=STT_LANGUAGE)
        
        print("3️⃣  Loading text-to-speech...")
        self.tts = TTSEngine(rate=TTS_RATE)
        
        print("4️⃣  Connecting to database...")
        self.db = DatabaseManager(DATABASE_URL)
        items_count = len(self.db.get_all_items())
        print(f"    ✅ {items_count} items in menu")
        
        print("5️⃣  Loading conversation manager...")
        self.conversation = ConversationManager(self.db)
        
        print("\\n" + "="*60)
        print("✅ CHHOTU AGENT READY!")
        print("="*60)
    
    def on_wake_word_detected(self):
        print("\\n🎙️  Starting conversation...\\n")
        
        greeting = self.conversation.start_conversation()
        print(f"🤖 Chhotu: {greeting}")
        self.tts.speak(greeting, print_text=False)
        
        self.conversation_loop()
    
    def conversation_loop(self):
        max_turns = 15
        
        for turn in range(1, max_turns + 1):
            print(f"\\n[Turn {turn}]")
            user_text = self.stt.listen_and_convert(timeout=10, phrase_time_limit=15)
            
            if not user_text:
                retry_msg = "I didn't hear you. Could you repeat?"
                print(f"🤖 Chhotu: {retry_msg}")
                self.tts.speak(retry_msg, print_text=False)
                continue
            
            print(f"👤 You: {user_text}")
            
            response = self.conversation.process_user_input(user_text)
            print(f"🤖 Chhotu: {response}")
            self.tts.speak(response, print_text=False)
            
            state = self.conversation.state_machine.current_state.value
            if state in ['order_placed', 'cancelled']:
                print("\\n" + "="*60)
                print("✅ Conversation complete!")
                print("="*60)
                self.conversation.reset_context()
                break
    
    def run(self):
        print("\\n" + "="*60)
        print("🎙️  CHHOTU VOICE ORDERING SYSTEM")
        print("="*60)
        print(f"\\n📋 Wake Word: '{WAKE_WORD.upper()}'")
        print("\\n💡 How to use:")
        print(f"   1. Say '{WAKE_WORD.title()}' to activate")
        print("   2. Tell me what to order")
        print("   3. Answer questions (quantity, location, payment)")
        print("   4. Confirm your order")
        print("\\n⚠️  Press Ctrl+C to exit\\n")
        
        try:
            self.wake_detector.start_detection(callback=self.on_wake_word_detected)
        except KeyboardInterrupt:
            print("\\n\\n" + "="*60)
            print("👋 SHUTTING DOWN")
            print("="*60)
            print("\\nThank you! 🎉\\n")

if __name__ == "__main__":
    db_check = DatabaseManager(DATABASE_URL)
    items = db_check.get_all_items()
    
    if len(items) == 0:
        print("\\n⚠️  Database is empty!")
        print("💡 Run: python scripts/setup_database.py\\n")
        sys.exit(1)
    
    agent = ChhotuVoiceAgent()
    agent.run()
'''
    
    # =====================================================================
    # TEST MICROPHONE SCRIPT
    # =====================================================================
    
    test_mic = '''#!/usr/bin/env python3
"""Test Microphone"""
import pyaudio
import numpy as np

def test_microphone():
    p = pyaudio.PyAudio()
    
    print("\\n🎤 AVAILABLE AUDIO DEVICES:")
    print("="*60)
    
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            print(f"📍 Device {i}: {info['name']}")
    
    print("="*60)
    print("\\n🔊 Testing microphone (3 seconds)...\\n")
    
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
        
        print(f"\\n📊 Audio level: {audio_level:.2f}")
        
        if audio_level > 100:
            print("✅ Good audio detected!")
        else:
            print("⚠️  Audio seems low. Speak louder or check mic.")
        
        print("\\n✅ Microphone works!\\n")
        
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
'''
    
    # Write all scripts
    write_file(root / "scripts/setup_database.py", setup_db)
    write_file(root / "scripts/check_database.py", check_db)
    write_file(root / "scripts/run_agent_text.py", text_agent)
    write_file(root / "scripts/run_agent_with_wakeword.py", main_agent)
    write_file(root / "scripts/test_microphone.py", test_mic)
    
    print("\n" + "="*70)
    print("✅ ALL SCRIPTS CREATED!")
    print("="*70)
    print("\nScripts created:")
    print("  • scripts/setup_database.py")
    print("  • scripts/check_database.py")
    print("  • scripts/run_agent_text.py")
    print("  • scripts/run_agent_with_wakeword.py ⭐")
    print("  • scripts/test_microphone.py")
    print("\n🎯 Next Steps:")
    print("  1. python scripts/setup_database.py")
    print("  2. python scripts/check_database.py")
    print("  3. python scripts/test_microphone.py")
    print("  4. python scripts/run_agent_with_wakeword.py")

if __name__ == "__main__":
    main()

