# CrowdSync-Uni

## The Problem

Walking across campus only to find your library is either packed or unexpectedly loud is a familiar waste of time. Seat count alone doesn't tell the full story — a "social" library with open seats is still useless if you need silence, and a "Silent Zone" with people talking is worse than a busy café. CrowdSync-Uni treats **noise** and **occupancy** as two separate things and reasons about them together, rather than just tracking "full or not."

## How It Works

CrowdSync-Uni is a Python system backed by a local SQLite database:

| Script | Purpose |
|---|---|
| `setup_db.py` | Creates the `reports` table (run once) |
| `CrowdSync-Uni-Monitor-updated.py` | Takes a live student report (location, noise, seats) and saves it |
| `campus_dashboard.py` | Shows the most recent report for every location, in a clean table |
| `app.py` | Flask web app for submitting and viewing reports |
| `check_status.py` | Looks up the latest report for one specific location by name |

A report is built from three inputs:

- **Location** — one of 4 pre-mapped campus spots, including dedicated Silent Zones
- **Noise Level** — 1 (Silent) to 5 (Chaotic)
- **Seat Availability** — Full / Few Seats / Plenty of Space

The core logic lives in `CrowdSync-Uni-Monitor-updated.py` and is zone-aware: a noise level that's totally fine in a social library triggers a **⚠️ Protocol Breach** warning if reported in a Silent Zone. That distinction — the same noise meaning something different depending on where you are — is the actual problem this project solves.

```
Location = Silent Zone  +  Noise ≥ 3   →  ⚠️ NOISY (Protocol Breach)
Noise ≤ 2  +  Seats = Plenty           →  ✅ OPTIMAL
```

Every report is saved to `campus.db` with a timestamp, so the system builds a live history instead of resetting each run.

## Getting Started

```bash
python3 setup_db.py    # one-time: creates campus.db
python3 CrowdSync-Uni-Monitor-updated.py   # submit a live report
python3 campus_dashboard.py   # view latest status for all locations
python3 check_status.py      # look up one specific location
```

## Tech Stack

- **Python 3** — core logic and CLI
- **SQLite3** — persistent local storage across sessions
- Zone-aware conditional logic (not just a flat noise/seat threshold)

## Current Status

Working and tested locally. Reports persist across runs via SQLite, and `CrowdSync-Uni-Monitor-updated.py` validates numeric input so a bad entry fails gracefully instead of crashing the program.

## Roadmap

- [x] Core decision engine with zone-specific rules
- [x] Persistent storage (SQLite)
- [x] Input validation on the report flow
- [x] Web interface so reports can be submitted/viewed without running scripts locally

## Why This Project

Most "is it crowded" tools only count people. The actual insight here is that occupancy and noise are independent variables — and a system that only tracks one is solving the wrong problem for a student who specifically needs quiet, not just space.

## 🚀 Live Demo
Check out the live web interface here: [CrowdSync-Uni App](https://crowdsync-uni-osbq.onrender.com)

**A command-line tool that helps students find a study spot that's actually usable — not just empty.**
