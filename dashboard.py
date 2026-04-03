from datetime import time

import streamlit as st
import sqlite3
import pandas as pd
import json
import time


conn = sqlite3.connect("data.db")
cursor = conn.cursor()



def dashboard():
    st.title("Medication Reminder Dashboard")
    st.write("Welcome to your medication reminder dashboard!")
    st.write("Here you can view your medication schedule and logs.")

    col1, col2, col3 = st.columns(3)

    total_meds = cursor.execute("SELECT COUNT(*) FROM medications").fetchone()[0]
    total_taken = cursor.execute("SELECT COUNT(*) FROM dose_logs WHERE status='taken'").fetchone()[0]
    total_missed = cursor.execute("SELECT COUNT(*) FROM dose_logs WHERE status='missed'").fetchone()[0]

    col1.metric("Total Medications", total_meds)
    col2.metric("Doses Taken", total_taken)
    col3.metric("Doses Missed", total_missed)

    st.header("Medications")
    data = cursor.execute("SELECT * FROM medications").fetchall()
    df = pd.DataFrame(data, columns=["ID", "Name", "Dose", "Times"])
    df["Times"] = df["Times"].apply(lambda x: ", ".join(json.loads(x)))
    st.dataframe(df)
    
    st.header("Dose Logs")
    data = cursor.execute("SELECT * FROM dose_logs").fetchall()
    df = pd.DataFrame(data, columns=["ID", "Medication ID", "Time Taken", "Status"])
    st.dataframe(df)

    time.sleep(60)
    st.rerun()

if __name__ == "__main__":
    dashboard()

