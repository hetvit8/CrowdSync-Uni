import sqlite3
import datetime   
 # --- CONFIGURATION ---
locations = {
    "1": "Central Library GICT",
    "2": "SAS Library",
    "3": "UC silent study",
    "4": "SAS silent study"
}

noise_scale = {
    "1": "Pin-drop (Silent)",
    "2": "Whisper (Quiet)",
    "3": "Active (Moderate talking)",
    "4": "Loud (Distracting)",
    "5": "Chaotic (Shouting/Noise)"
}

seat_scale = {
    "0": "Full (No seats)",
    "1": "Few scattered seats",
    "2": "Plenty of seats"
}

# --- INPUT SECTION ---
print("--- UNIVERSITY CROWDSYNC: LIVE REPORT ---")

# Show Locations
for k, v in locations.items(): print(f"{k}: {v}")
loc_choice = input("Select Location: ")

# Show Noise Options
print("\n--- Noise Levels ---")
for k, v in noise_scale.items(): print(f"{k}: {v}")
noise_choice = input("Select Noise (1-5): ")

# Show Seat Options
print("\n--- Seat Availability ---")
for k, v in seat_scale.items(): print(f"{k}: {v}")
seat_choice = input("Select Seats (0-2): ")

# --- SYSTEM LOGIC (The Brain) ---
if loc_choice in locations:
    # Convert inputs to integers for math/logic
    noise_lv = int(noise_choice)
    seat_lv = int(seat_choice)
    place_name = locations[loc_choice]
    
    print(f"\n>> RESULT FOR: {place_name} <<")

    # LOGIC 1: The "No Brainer" (It's full)
    if seat_lv == 0:
        print("Final Status: ❌ FULL. Do not bother coming.")

    # LOGIC 2: Silent Zone Violations (Locations 3 and 4)
    elif loc_choice in ["3", "4"] and noise_lv >= 3:
        print("Final Status: ⚠️ NOISY. This is a Silent Zone—Avoid.")

    # LOGIC 3: The "Golden Opportunity"
    elif noise_lv <= 2 and seat_lv == 2:
        print("Final Status: ✅ OPTIMAL. Quiet and plenty of space!")

    # LOGIC 4: Everything else
    else:
        print("Final Status: ℹ️ MODERATE. It's okay, but not perfect.")

else:
    print("Selection Error: Please restart the script.")

# --- DAY 2: SAVE TO DATABASE ---
try:
    conn = sqlite3.connect("campus.db")
    cursor = conn.cursor()
    
    # We use '?' as placeholders to keep the data safe
    cursor.execute('''
        INSERT INTO reports (location, noise_level, seats_level) 
        VALUES (?, ?, ?)
    ''', (place_name, noise_lv, seat_lv))
    
    conn.commit()
    conn.close()
    print("✅ Report successfully archived in the campus vault.")
except Exception as e:
    print(f"❌ Error saving to database: {e}")