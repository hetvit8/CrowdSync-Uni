from flask import Flask, request
import sqlite3
import datetime
import os
import pytz 
from zoneinfo import ZoneInfo

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "campus.db")

app = Flask(__name__)

locations = {
    "1": "Central Library GICT",
    "2": "SAS Library",
    "3": "UC silent study",
    "4": "SAS silent study"
}

noise_lookup = {
    "1": "Silent", "2": "Quiet", "3": "Moderate", "4": "Loud", "5": "Chaotic"
}

seat_lookup = {
    "0": "Full", "1": "Few Seats", "2": "Plenty"
}

SILENT_ZONES = ["3", "4"]

# Shared CSS for both pages - calm academic theme: navy + soft blue + cream
PAGE_STYLE = """
<style>
    body {
        font-family: 'Georgia', 'Times New Roman', serif;
        background-color: #F4F1EA;
        color: #1B2A4A;
        max-width: 800px;
        margin: 40px auto;
        padding: 0 20px;
        line-height: 1.5;
    }
    h1 {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-weight: 700;
        color: #1B2A4A;
        border-bottom: 3px solid #2E5266;
        padding-bottom: 12px;
        margin-bottom: 4px;
    }
    .subtitle {
        font-family: 'Helvetica Neue', Arial, sans-serif;
        color: #5C6B7A;
        font-size: 0.95em;
        margin-top: 0;
        margin-bottom: 24px;
    }
    a.button {
        display: inline-block;
        font-family: 'Helvetica Neue', Arial, sans-serif;
        background-color: #2E5266;
        color: #F4F1EA;
        padding: 10px 20px;
        border-radius: 4px;
        text-decoration: none;
        font-size: 0.9em;
        font-weight: 600;
        margin-bottom: 24px;
    }
    a.button:hover {
        background-color: #1B2A4A;
    }
    table {
        width: 100%;
        border-collapse: collapse;
        font-family: 'Helvetica Neue', Arial, sans-serif;
        background-color: #FFFFFF;
        box-shadow: 0 1px 4px rgba(27, 42, 74, 0.12);
    }
    th {
        background-color: #1B2A4A;
        color: #F4F1EA;
        text-align: left;
        padding: 12px 16px;
        font-size: 0.85em;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }
    td {
        padding: 12px 16px;
        border-bottom: 1px solid #E3DFD3;
        font-size: 0.95em;
    }
    tr:last-child td {
        border-bottom: none;
    }
    .status {
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 4px;
        font-size: 0.85em;
        display: inline-block;
    }
    .status-optimal { background-color: #DCEFE3; color: #1E6B42; }
    .status-moderate { background-color: #FCEFD8; color: #8A5A0E; }
    .status-breach, .status-full { background-color: #F8DEDE; color: #A12C2C; }
    .timestamp {
        color: #8A8F98;
        font-size: 0.85em;
    }
    form {
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 6px;
        box-shadow: 0 1px 4px rgba(27, 42, 74, 0.12);
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
    label {
        display: block;
        font-weight: 600;
        font-size: 0.85em;
        color: #5C6B7A;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 6px;
    }
    select {
        width: 100%;
        padding: 10px;
        margin-bottom: 20px;
        border: 1px solid #D6D2C4;
        border-radius: 4px;
        font-size: 1em;
        background-color: #FAFAF7;
    }
    button {
        background-color: #2E5266;
        color: #F4F1EA;
        border: none;
        padding: 12px 24px;
        border-radius: 4px;
        font-size: 1em;
        font-weight: 600;
        cursor: pointer;
    }
    button:hover {
        background-color: #1B2A4A;
    }
    .confirm-box {
        background-color: #DCEFE3;
        border: 1px solid #1E6B42;
        color: #1E6B42;
        padding: 20px;
        border-radius: 6px;
        font-family: 'Helvetica Neue', Arial, sans-serif;
    }
</style>
"""


def get_status_class(loc_choice, noise_lv, seat_lv):
    """Returns a short code used to pick a CSS class + label for the status badge."""
    if seat_lv == 0:
        return "full", "Full"
    elif loc_choice in SILENT_ZONES and noise_lv >= 3:
        return "breach", "Noise Breach"
    elif noise_lv <= 2 and seat_lv == 2:
        return "optimal", "Optimal"
    else:
        return "moderate", "Moderate"


@app.route("/")
def show_dashboard():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # Newest report per location, ordered by most recently reported first.
    # We grab the latest row per location, then sort those by id descending.
   # Newest report per location, ordered by most recently reported first.
    cursor.execute("""
        SELECT location, noise_level, seats_level, timestamp 
        FROM reports 
        WHERE id IN (
            SELECT MAX(id) FROM reports GROUP BY location
        )
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    # Reverse lookup: location name -> location key, needed for status logic
    name_to_key = {v: k for k, v in locations.items()}

    html = PAGE_STYLE
    html += "<h1>CrowdSync-Uni</h1>"
    html += "<p class='subtitle'>Live study space status, most recent reports first</p>"
    html += "<a class='button' href='/report'>+ Submit a Report</a>"

    if not rows:
        html += "<p>No reports yet. Be the first to submit one.</p>"
    else:
        html += "<table>"
        html += "<tr><th>Location</th><th>Noise</th><th>Seats</th><th>Status</th><th>Last Updated</th></tr>"
        for row in rows:
            loc_name, noise_val, seat_val, timestamp = row
            loc_key = name_to_key.get(loc_name, "")
            noise_text = noise_lookup.get(str(noise_val), "???")
            seat_text = seat_lookup.get(str(seat_val), "???")
            status_class, status_label = get_status_class(loc_key, noise_val, seat_val)

            html += "<tr>"
            html += f"<td>{loc_name}</td>"
            html += f"<td>{noise_text}</td>"
            html += f"<td>{seat_text}</td>"
            html += f"<td><span class='status status-{status_class}'>{status_label}</span></td>"
            html += f"<td class='timestamp'>{timestamp}</td>"
            html += "</tr>"
        html += "</table>"

    return html


@app.route("/report", methods=["GET", "POST"])
def submit_report():
    if request.method == "POST":
        loc_choice = request.form.get("location")
        noise_choice = request.form.get("noise")
        seat_choice = request.form.get("seats")
        if (loc_choice not in locations or noise_choice not in noise_lookup
                or seat_choice not in seat_lookup):
            return "Invalid report. Please go back and try again.", 400
        noise_lv = int(noise_choice)
        seat_lv = int(seat_choice)
        place_name = locations[loc_choice]

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        local_tz = ZoneInfo("Asia/Kolkata")
        local_time = datetime.datetime.now(local_tz).strftime("%Y-%m-%d %I:%M %p")
        cursor.execute(
            "INSERT INTO reports (location, noise_level, seats_level, timestamp) VALUES (?, ?, ?, ?)",
            (place_name, noise_lv, seat_lv, local_time)
        )
        conn.commit()
        conn.close()

        return PAGE_STYLE + f"""
            <h1>Report Submitted</h1>
            <div class="confirm-box">
                ✅ Saved report for <strong>{place_name}</strong> at {local_time}.
            </div>
            <br>
            <a class="button" href="/">← Back to Dashboard</a>
        """

    location_options = "".join(f"<option value='{k}'>{v}</option>" for k, v in locations.items())
    noise_options = "".join(f"<option value='{k}'>{v}</option>" for k, v in noise_lookup.items())
    seat_options = "".join(f"<option value='{k}'>{v}</option>" for k, v in seat_lookup.items())

    return PAGE_STYLE + f"""
        <h1>Submit a Report</h1>
        <p class="subtitle">Tell other students what it's like right now</p>
        <form method="POST">
            <label>Location</label>
            <select name="location">{location_options}</select>

            <label>Noise Level</label>
            <select name="noise">{noise_options}</select>

            <label>Seats Available</label>
            <select name="seats">{seat_options}</select>

            <button type="submit">Submit Report</button>
        </form>
    """


if __name__ == "__main__":
    app.run()
