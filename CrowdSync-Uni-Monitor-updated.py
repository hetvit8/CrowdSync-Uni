import sqlite3
import datetime
import os

# --- DATABASE CONFIGURATION ---
# This ensures 'campus.db' is always in the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

# --- APP DATA ---
locations = {
    "1": "Central Library GICT",
    "2": "SAS Library",
    "3": "UC silent study",
    "4": "SAS silent study"
}

# --- INPUT SECTION ---
print("="*40)
print("   UNIVERSITY CROWDSYNC: LIVE REPORT")
print("="*40)

# 1. Location Selection
for k, v in locations.items(): 
    print(f" {k} -> {v}")
loc_choice = input("\nSelect Location (Number): ")

if loc_choice in locations:
    place_name = locations[loc_choice]
    
    # 2. Noise Selection with clear UI hints
    print("\n[ NOISE LEVEL ]")
    print(" 1:Silent | 2:Quiet | 3:Moderate | 4:Loud | 5:Chaotic")
    noise_choice = input("Enter choice (1-5): ")

    # 3. Seat Selection with clear UI hints
    print("\n[ SEAT AVAILABILITY ]")
    print(" 0:Full | 1:Few Seats | 2:Plenty of Space")
    seat_choice = input("Enter choice (0-2): ")

    if noise_choice not in ["1", "2", "3", "4", "5"] or seat_choice not in ["0", "1", "2"]:
        print("\n❌ Noise must be 1-5 and Seats 0-2. Please run the script again.")
        exit()

    # Convert to integers for logic
    try:
        noise_lv = int(noise_choice)
        seat_lv = int(seat_choice)
    except:
        print("\n❌ Noise and Seats must be numbers. Please run the script again.")
        exit()

    # --- SYSTEM LOGIC (The Brain) ---
    print("\n" + "-"*30)
    print(f"REPORTING FOR: {place_name}")
    
    if seat_lv == 0:
        status = "❌ FULL. Do not bother coming."
    elif loc_choice in ["3", "4"] and noise_lv >= 3:
        status = "⚠️ NOISY. This is a Silent Zone—Avoid."
    elif noise_lv <= 2 and seat_lv == 2:
        status = "✅ OPTIMAL. Quiet and plenty of space!"
    else:
        status = "ℹ️ MODERATE. It's okay, but not perfect."
    
    print(f"STATUS: {status}")
    print("-"*30)

    # --- SAVE TO DATABASE ---
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Capture current local time
        local_time = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p") 

        cursor.execute('''
            INSERT INTO reports (location, noise_level, seats_level, timestamp) 
            VALUES (?, ?, ?, ?)
        ''', (place_name, noise_lv, seat_lv, local_time))
        
        conn.commit()
        conn.close()
        print(f"Successfully archived in vault at {local_time}.")

    except Exception as e:
        print(f"❌ Database Error: {e}")

else:
    print("\n[!] Invalid selection. Please run the script again.")
