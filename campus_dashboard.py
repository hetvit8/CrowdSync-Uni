import sqlite3
import os

# --- 1. PATH SETUP ---
# This finds the folder where this script is saved so it can find 'campus.db'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

def show_dashboard():
    # --- 2. THE HEADER ---
    print("\n" + "="*55)
    print("        OFFICIAL CAMPUS LIVE DASHBOARD")
    print("="*55)
    # The :<25 and :<12 are "spacers" to make the columns line up perfectly
    print(f"{'LOCATION':<25} | {'NOISE':<12} | {'SEATS':<12}")
    print("-" * 55)

    # --- 3. DATABASE CONNECTION ---
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # This SQL query gets the MOST RECENT report for every unique location
        query = """
            SELECT location, noise_level, seats_level 
            FROM reports 
            WHERE id IN (SELECT MAX(id) FROM reports GROUP BY location)
        """
        cursor.execute(query)
        rows = cursor.fetchall()

        # --- 4. THE TRANSLATORS (Dictionaries) ---
        # These turn the numbers (1, 2, 3) back into human words
        noise_lookup = {
            "1": "Silent", 
            "2": "Quiet", 
            "3": "Moderate", 
            "4": "Loud", 
            "5": "Chaotic"
        }
        
        seat_lookup = {
            "0": "Full", 
            "1": "Few Seats", 
            "2": "Plenty"
        }

        # --- 5. THE LOOP (Processing each location) ---
        if not rows:
            print("No reports found. Run CrowdSync-Uni-Monitor-updated.py to add some!")
        else:
            for row in rows:
                # row[0] = location name, row[1] = noise num, row[2] = seat num
                loc_name = row[0]
                
                # We turn the number into a string, then look it up in the dictionary
                # .get() provides a fallback ("???") if the number is missing
                noise_text = noise_lookup.get(str(row[1]), "???")
                seat_text = seat_lookup.get(str(row[2]), "???")

                # Print the final formatted row
                print(f"{loc_name:<25} | {noise_text:<12} | {seat_text:<12}")

        conn.close()

    except Exception as e:
        print(f"❌ Error accessing database: {e}")

    print("="*55 + "\n")

# --- 6. START THE SCRIPT ---
if __name__ == "__main__":
    show_dashboard()