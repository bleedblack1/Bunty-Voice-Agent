#!/usr/bin/env python3
"""Setup Database with Default Items"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database.db_manager import DatabaseManager
from config.settings import DATABASE_URL

def setup_sample_data():
    print("\n" + "="*60)
    print("🗄️  bunty  DATABASE SETUP")
    print("="*60 + "\n")
    
    db = DatabaseManager(DATABASE_URL)
    print("✅ Database connected\n")
    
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
    
    print(f"\n📊 Added: {added}, Skipped: {skipped}")
    print(f"📦 Total: {len(db.get_all_items())} items\n")
    print("="*60)
    print("✅ Database ready!")
    print("="*60 + "\n")

if __name__ == "__main__":
    setup_sample_data()
