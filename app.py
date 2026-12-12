import streamlit as st


st.set_page_config(page_title="Smart Student Planner", page_icon="📚", layout="centered")

st.title("📚 Smart Student Planner")
st.write(
    "Plan your study time before exam day. Each subject gets **8 hours** of study time."
)

st.subheader("Your study details")

number_of_subjects = st.slider("How many subjects do you need to study?", 1, 12, 5)
daily_study_hours = st.slider("How many hours can you study each day?", 1, 12, 4)
days_until_exam = st.slider("How many days are left until your exam?", 1, 90, 14)

hours_per_subject = 8
total_study_hours = number_of_subjects * hours_per_subject
available_study_hours = daily_study_hours * days_until_exam
days_needed = total_study_hours / daily_study_hours
hours_per_day_to_finish = total_study_hours / days_until_exam

st.subheader("Your study plan")
col1, col2, col3 = st.columns(3)
col1.metric("Total study hours", f"{total_study_hours} hours")
col2.metric("Study time available", f"{available_study_hours} hours")
col3.metric("Estimated days needed", f"{days_needed:.1f} days")

st.write(
    f"To give all **{number_of_subjects} subjects** 8 hours each, you need "
    f"**{total_study_hours} hours** in total."
)
st.write(
    f"Try to study about **{hours_per_day_to_finish:.1f} hours per day** "
    "to complete the plan before your exam."
)

if available_study_hours >= total_study_hours:
    st.success("You have enough study time for this plan. Keep a steady daily routine!")
else:
    remaining_hours = total_study_hours - available_study_hours
    st.warning(
        f"Your current schedule is short by **{remaining_hours} hours**. "
        "If possible, add study time each day or focus on the subjects that need it most."
    )

st.subheader("Hours by subject")
for subject_number in range(1, number_of_subjects + 1):
    st.write(f"Subject {subject_number}: **{hours_per_subject} hours**")

st.caption("Tip: Take short breaks and spread each subject's study time across several days.")
