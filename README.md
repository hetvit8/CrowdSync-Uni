# CrowdSync-Uni
# CrowdSync-Uni: Intelligent Study-Space Monitor

### 📍 Project Overview
CrowdSync-Uni is a system designed to solve the "across-campus" friction of finding a quality study spot. Instead of walking to a library only to find it loud or full, students use this logic engine to report and check live environmental statuses.

The system is specifically calibrated for **[Insert Your University Name Here]**, recognizing the difference between social libraries and strictly silent study zones.

---

### 🚀 Day 1 Progress: The Logic Engine
The core of the system is a context-aware decision engine built in Python.

**Key Features implemented:**
* **University Mapping:** Pre-defined locations including the Central Library and Silent Vaults.
* **Qualitative Perception Scaling:** Translates human feelings (e.g., "Whisper-quiet") into structured data (1-5 scale).
* **Occupancy Tracking:** A 3-tier seat availability system (Full, Few, Plenty).
* **Contextual Alerts:** The system triggers "Protocol Breach" warnings specifically when noise is detected in designated Silent Zones.

---

### 🛠️ Tech Stack
* **Language:** Python 3.x
* **Logic:** Conditional Branching (Nested If/Else)
* **Data Structure:** Python Dictionaries (Key-Value Mapping)

---

### 📋 How It Works (Day 1 Logic)
The script evaluates three primary variables:
1. **Location Type:** (Social vs. Silent)
2. **Noise Level:** (1-5)
3. **Seat Availability:** (0-2)

**Example Logic:**
- If Location = `The Vault` AND Noise >= `3`, Status = `⚠️ NOISY (Breach)`.
- If Noise <= `2` AND Seats = `2`, Status = `✅ OPTIMAL`.

---

### 📈 Roadmap
- [x] **Day 1:** Build Logic Engine and User Input flow.
- [x] **Day 2:** Implement SQLite Database for persistent memory.
- [x] **Day 3:** Create a "Search" function for students across campus.
