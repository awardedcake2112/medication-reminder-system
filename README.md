# 💊 Medication Reminder System

A Python app that sends desktop notifications when it's time to take your medication, logs every dose, and displays your history on a live Streamlit dashboard.

![Dashboard Screenshot]![alt text](image.png)

---

## Features

- Add medications with custom dosing times
- Background reminder thread that checks every minute and fires desktop notifications
- Mark each dose as taken or missed
- Streamlit dashboard with live metrics and dose history
- Auto-refreshing dashboard — no need to reload manually

---

## Tech Stack

| Layer | Tools |
|-------|-------|
| Language | Python 3.13 |
| Database | SQLite |
| Notifications | Plyer |
| Dashboard | Streamlit |
| Data | Pandas |
| Threading | Python `threading` module |

---

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/awardedcake2112/medication-reminder-system
cd medication-reminder-system

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the reminder app
python app.py

# 5. In a separate terminal, run the dashboard
streamlit run dashboard.py
```

---

## Usage

**Adding a medication:**
```
1. Add medication
Enter medication name: Aspirin
Enter dose: 100mg
Enter times (comma-separated): 08:00,20:00
```

**When a reminder fires:**
```
Reminder: Take Aspirin - 100mg now!
Did you take Aspirin? (y/n): y
```

**Dashboard** auto-refreshes every 60 seconds at `http://localhost:8501`

---

## Project Structure

```
medication-reminder-system/
├── app.py            # CLI app + background reminder thread
├── dashboard.py      # Streamlit dashboard
├── data.db           # SQLite database (auto-created on first run)
├── requirements.txt
└── README.md
```

---

## Future Features

- [ ] Adherence rate calculation (% of doses taken over last 30 days)
- [ ] Refill reminders based on remaining quantity
- [ ] Weekly summary email report
- [ ] Support for weekly and as-needed (PRN) schedules
- [ ] Adherence calendar heatmap on the dashboard
- [ ] Drug interaction checker via OpenFDA API

---

## Author

[@awardedcake2112](https://github.com/awardedcake2112)
