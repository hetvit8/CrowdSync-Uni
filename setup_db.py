import sqlite3

# 1. Connect to the database file (it creates it if it doesn't exist)
connection = sqlite3.connect("campus.db")
cursor = connection.cursor()

# 2. Create the table with 5 columns
# id: a unique number for every report
# location, noise, seats: your data from yesterday
# timestamp: the date and time it happened (automatic!)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT,
        noise_level INTEGER,
        seats_level INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')

# 3. Save and close
connection.commit()
connection.close()
print("Database and table 'reports' created successfully!")