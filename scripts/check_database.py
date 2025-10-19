#!/usr/bin/env python3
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
    
    print("\n" + "="*60)
    print("📊 DATABASE STATUS")
    print("="*60 + "\n")
    
    db = DatabaseManager(DATABASE_URL)
    items = db.get_all_items()
    
    print(f"📦 Total items: {len(items)}\n")
    
    if items:
        print(f"{'Name':<20} {'Price':<10} {'Category':<12} {'Stock'}")
        print("-"*60)
        for item in sorted(items, key=lambda x: x.category):
            status = "✅" if item.available else "❌"
            print(f"{item.name:<20} ₹{item.price:<9.0f} {item.category:<12} {item.stock_quantity} {status}")
        print("-"*60)
    
    orders = db.get_all_orders(limit=5)
    if orders:
        print(f"\n📦 Recent orders: {len(orders)}")
        for order in orders:
            print(f"  • {order.order_number} - {order.status} - ₹{order.final_amount}")
    
    print("\n" + "="*60)
    print("✅ Database is ready!")
    print("="*60 + "\n")

if __name__ == "__main__":
    check_database()
