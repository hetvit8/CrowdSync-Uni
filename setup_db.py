import os
import sqlite3

# This ensures the database is created in the SAME folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

connection = sqlite3.connect(db_path)
cursor = connection.cursor() # <--- This was missing!

# Create table: timestamp is now TEXT for our manual time
cursor.execute('''
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT,
        noise_level INTEGER,
        seats_level INTEGER,
        timestamp TEXT
    )
''')

connection.commit()
connection.close()
print(f"✅ Database created/synced at: {db_path}")
