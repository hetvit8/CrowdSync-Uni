import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

noise_desc = {"1": "Silent", "2": "Quiet", "3": "Moderate", "4": "Loud", "5": "Chaotic"}
seat_desc = {"0": "Full", "1": "Some seats", "2": "Plenty of space"}

def get_latest_status():
    print("--- CROWDSYNC: LIVE VIEWER ---")
    target = input("Which library do you want to check? ")

    if not os.path.exists(db_path):
        print("❌ Database not found. Run setup_db.py first!")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = "SELECT noise_level, seats_level, timestamp, location FROM reports WHERE location LIKE ? ORDER BY id DESC LIMIT 1"
    cursor.execute(query, ('%' + target + '%',))
    result = cursor.fetchone()

    if result:
        noise, seats, time, full_name = result
        print(f"\n--- Latest Report for {full_name} ---")
        print(f"🔊 Noise: {noise_desc.get(str(noise))}")
        print(f"🪑 Seats: {seat_desc.get(str(seats))}")
        print(f"⏰ Reported at: {time}")
    else:
        print("\n❌ No reports found for that location.")
    conn.close()

get_latest_status()