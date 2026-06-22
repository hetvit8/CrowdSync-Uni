from flask import Flask
import sqlite3
import os

# Same database path logic you already use in your other scripts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

app = Flask(__name__)

# These are the same lookup dictionaries from dashboard.py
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


# This is a "route" - it means: when someone visits localhost:5000/
# run this function, and show the browser whatever it returns
@app.route("/")
def show_dashboard():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = """
        SELECT location, noise_level, seats_level
        FROM reports
        GROUP BY location
        HAVING MAX(id)
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    # Build the HTML as one big string, piece by piece.
    # This is the same idea as your print() statements in dashboard.py,
    # just building HTML text instead of terminal text.
    html = "<h1>CrowdSync-Uni: Live Dashboard</h1>"

    if not rows:
        html += "<p>No reports found yet. Go submit one!</p>"
    else:
        html += "<table border='1' cellpadding='8'>"
        html += "<tr><th>Location</th><th>Noise</th><th>Seats</th></tr>"
        for row in rows:
            loc_name = row[0]
            noise_text = noise_lookup.get(str(row[1]), "???")
            seat_text = seat_lookup.get(str(row[2]), "???")
            html += f"<tr><td>{loc_name}</td><td>{noise_text}</td><td>{seat_text}</td></tr>"
        html += "</table>"

    return html


if __name__ == "__main__":
    app.run(debug=True)
