import streamlit as st
from datetime import datetime
import pandas as pd

st.title("📚 SmartStudy AI - Advanced Planner")

st.markdown("Personalized study plan with subject-wise exam dates and difficulty levels.")

num_subjects = st.number_input("How many subjects?", min_value=1, max_value=10, step=1)

subjects_data = []

for i in range(num_subjects):
    st.subheader(f"Subject {i+1}")
    
    name = st.text_input(f"Subject Name {i+1}")
    exam_date = st.date_input(f"Exam Date {i+1}", key=f"date{i}")
    difficulty = st.slider(f"Difficulty (1-Easy to 5-Hard) {i+1}", 1, 5, 3)

    subjects_data.append({
        "name": name,
        "exam_date": exam_date,
        "difficulty": difficulty
    })

hours_per_day = st.number_input("Total Study Hours Per Day", min_value=1, max_value=15)

if st.button("Generate Smart Study Plan"):

    today = datetime.today().date()
    priorities = []
    
    for subject in subjects_data:
        days_left = (subject["exam_date"] - today).days
        
        if days_left <= 0:
            st.error(f"{subject['name']} exam date must be in future.")
            st.stop()
        
        urgency = 1 / days_left
        priority = subject["difficulty"] * urgency
        
        priorities.append(priority)
    
    total_priority = sum(priorities)
    
    st.subheader("📅 Daily Study Allocation")
    
    allocation_data = []

    for i, subject in enumerate(subjects_data):
        allocated_hours = (priorities[i] / total_priority) * hours_per_day
        
        st.write(f"✅ {subject['name']} → {round(allocated_hours,2)} hrs/day")
        
        allocation_data.append({
            "Subject": subject["name"],
            "Hours per Day": round(allocated_hours,2)
        })
    
    df = pd.DataFrame(allocation_data)
    
    st.subheader("📊 Time Distribution Chart")
    st.bar_chart(df.set_index("Subject"))
