import streamlit as st
from datetime import datetime

st.title("SmartStudy AI 📚")

subjects = st.text_input("Enter subjects (comma separated)")
exam_date = st.date_input("Select Exam Date")
hours_per_day = st.number_input("Hours you can study per day", min_value=1, max_value=12)

weak_subject = st.text_input("Which subject are you weakest in?")

if st.button("Generate Study Plan"):

    today = datetime.today().date()
    days_left = (exam_date - today).days

    if days_left <= 0:
        st.error("Exam date must be in the future!")
    else:
        st.success(f"Days left: {days_left}")

        subject_list = subjects.split(",")

        st.subheader("Your Daily Study Plan")

        for subject in subject_list:
            subject = subject.strip()

            if subject.lower() == weak_subject.lower():
                allocated_time = hours_per_day * 0.5
            else:
                allocated_time = (hours_per_day * 0.5) / (len(subject_list) - 1)

            st.write(f"{subject} → {round(allocated_time,1)} hrs per day")
