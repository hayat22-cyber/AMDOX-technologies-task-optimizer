
import streamlit as st
import pandas as pd
import plotly.express as px
from emotion_engine import analyze_text_emotion
from recommender import recommend_task
from database import log_mood, load_data, burnout_risk_check

st.set_page_config(page_title="Amdox AI Task Optimizer", layout="wide")

st.title("🧠 Amdox AI-Powered Task Optimizer (Final Submission)")

st.sidebar.header("Employee Mood Input")
employee = st.sidebar.text_input("Employee Name")
department = st.sidebar.text_input("Department")
text_input = st.sidebar.text_area("Describe your current mood")

if st.sidebar.button("Analyze & Recommend"):
    emotion, score = analyze_text_emotion(text_input)
    task = recommend_task(emotion)
    
    log_mood(employee, department, emotion, score)
    
    st.success(f"Detected Emotion: {emotion}")
    st.info(f"Recommended Task: {task}")
    
    risk = burnout_risk_check(employee)
    if risk:
        st.error("⚠ Burnout Risk Detected – HR Notification Triggered")

st.header("📊 HR Dashboard")

data = load_data()

if not data.empty:
    col1, col2 = st.columns(2)
    
    avg_score = data["Score"].mean()
    stress_percent = (data["Emotion"].isin(["Negative", "Highly Stressed"]).mean()) * 100
    
    col1.metric("Average Sentiment Score", f"{avg_score:.2f}")
    col2.metric("Stress Percentage", f"{stress_percent:.1f}%")
    
    st.subheader("Team Emotion Distribution")
    fig1 = px.histogram(data, x="Emotion")
    st.plotly_chart(fig1, use_container_width=True)
    
    st.subheader("Mood Trend Over Time")
    trend = data.groupby("Timestamp")["Score"].mean().reset_index()
    fig2 = px.line(trend, x="Timestamp", y="Score")
    st.plotly_chart(fig2, use_container_width=True)
    
    st.subheader("Full Mood Log")
    st.dataframe(data)
else:
    st.write("No data recorded yet.")
