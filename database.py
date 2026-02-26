
import pandas as pd
from datetime import datetime
import os

DB_FILE = "employee_mood_data.csv"

def log_mood(name, dept, emotion, score):
    if not name:
        return
    
    entry = pd.DataFrame({
        "Employee": [name],
        "Department": [dept],
        "Emotion": [emotion],
        "Score": [score],
        "Timestamp": [datetime.now()]
    })
    
    if os.path.exists(DB_FILE):
        df = pd.read_csv(DB_FILE)
        df = pd.concat([df, entry], ignore_index=True)
    else:
        df = entry
        
    df.to_csv(DB_FILE, index=False)

def load_data():
    if os.path.exists(DB_FILE):
        df = pd.read_csv(DB_FILE)
        df["Timestamp"] = pd.to_datetime(df["Timestamp"])
        return df
    else:
        return pd.DataFrame()

def burnout_risk_check(employee):
    if not os.path.exists(DB_FILE):
        return False
    
    df = pd.read_csv(DB_FILE)
    recent = df[df["Employee"] == employee].tail(5)
    
    if len(recent) >= 3 and (recent["Emotion"].isin(["Negative","Highly Stressed"]).sum() >= 3):
        return True
    
    return False
