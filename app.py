import sqlite3 as sq3
import datetime
import json
import time
from plyer import notification
import threading

conn = sq3.connect('data.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS medications (
        id INTEGER PRIMARY KEY,
        name TEXT,
        dose TEXT,
        times TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS dose_logs (
        id INTEGER PRIMARY KEY,
        medicine_name TEXT,
        time_taken TEXT,
        status TEXT
    )
""")

conn.commit() 

def add_medication(name, dose, times):
    cursor.execute("INSERT INTO medications (name, dose, times) VALUES (?, ?, ?)", (name, dose, json.dumps(times)))
    conn.commit() 

def reminder():
    data = cursor.execute("SELECT * FROM medications").fetchall()
    now = datetime.datetime.now().strftime("%H:%M")
    for row in data:
        times_list = json.loads(row[3])
        if now in times_list:
            notification.notify(
                title="Medication Reminder",
                message=f"Take {row[1]} - {row[2]}",
                timeout=10)
            response = input(f"Did you take {row[1]}? (y/n): ")
            if response == "y":
                cursor.execute("INSERT INTO dose_logs (medicine_name, time_taken, status) VALUES (?, ?, ?)", 
                   (row[1], now, "taken"))
                conn.commit()
            else:
                cursor.execute("INSERT INTO dose_logs (medicine_name, time_taken, status) VALUES (?, ?, ?)", 
                   (row[1], now, "missed"))
                conn.commit()



def logs():
    logs = cursor.execute("SELECT * FROM dose_logs").fetchall()
    for log in logs:
        print(f"Medicine: {log[1]}, Time Taken: {log[2]}")

def reminder_loop():
    while True:
        reminder()
        time.sleep(60)


thread = threading.Thread(target=reminder_loop, daemon=True)
thread.start()

while True:
    print ("Hello! This is your medication reminder app.")
    print ("What would you like to do?")
    print ("1. Add medication ")
    print ("2. View medication logs ")
    print ("3. Exit")
    choice = input("Make your choice: (1/2/3) ")
    if choice == "1":
        name = input("Enter medication name: ")
        dose = input("Enter dose: ")
        times = input("Enter times (comma-separated): ").split(",")
        times = [time.strip() for time in times]
        add_medication(name, dose, times)
    elif choice == "2":
        logs()
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")





