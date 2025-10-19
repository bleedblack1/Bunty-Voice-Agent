#!/usr/bin/env python3
"""Check if everything is set up correctly"""

import sys
from pathlib import Path

print("="*60)
print("DIAGNOSTIC CHECK")
print("="*60)

# 1. Check current directory
current_dir = Path.cwd()
print(f"\n1. Current directory: {current_dir}")

# 2. Check if files exist
print("\n2. Checking files:")
files_to_check = [
    "src/database/__init__.py",
    "src/database/models.py", 
    "src/database/db_manager.py"
]

for file_path in files_to_check:
    full_path = current_dir / file_path
    if full_path.exists():
        size = full_path.stat().st_size
        print(f"  ✅ {file_path} ({size} bytes)")
    else:
        print(f"  ❌ {file_path} NOT FOUND")

# 3. Check file contents
print("\n3. Checking db_manager.py content:")
db_manager_file = current_dir / "src/database/db_manager.py"
if db_manager_file.exists():
    with open(db_manager_file, 'r') as f:
        first_lines = [f.readline().strip() for _ in range(5)]
    for i, line in enumerate(first_lines, 1):
        print(f"  Line {i}: {line[:60]}...")
else:
    print("  ❌ File not found")

# 4. Try import
print("\n4. Testing import:")
sys.path.insert(0, str(current_dir))

try:
    from src.database.db_manager import DatabaseManager
    print("  ✅ Import successful!")
    print(f"  ✅ DatabaseManager class: {DatabaseManager}")
except ImportError as e:
    print(f"  ❌ Import failed: {e}")
except Exception as e:
    print(f"  ❌ Other error: {e}")

# 5. Try creating database
print("\n5. Testing database creation:")
try:
    from src.database.db_manager import DatabaseManager
    db = DatabaseManager("sqlite:///:memory:")
    print("  ✅ Database created successfully!")
    
    # Try adding an item
    item = db.add_item("test", 99.0, "Test item", "food", 50)
    print(f"  ✅ Item added: {item.name}")
    
    # Try getting items
    items = db.get_all_items()
    print(f"  ✅ Retrieved {len(items)} items")
    
except Exception as e:
    print(f"  ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("DIAGNOSTIC COMPLETE")
print("="*60)

