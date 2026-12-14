import streamlit as st
import pandas as pd

from utils.database import (
    initialize_database,
    get_students,
    get_all_performance,
    get_all_resumes
)

st.set_page_config(
    page_title="Pathnova | Admin Dashboard",
    page_icon="🎓",
    layout="wide"
)

initialize_database()


# -------- DESIGN --------

st.markdown("""
<style>
.stApp {
    background-color: #FFFDF2;
}
section[data-testid="stSidebar"] {
    background-color: #F8F5FF;
}
h1, h2, h3 {
    color: #51475A;
}
div[data-testid="stMetric"] {
    background-color: #FFF8DF;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# -------- DATA --------

students = get_students()
performance = get_all_performance()
resumes = get_all_resumes()

# -------- HEADER --------

st.title("👩‍💼 Admin Dashboard")
st.write("Manage and monitor the Pathnova platform.")

# -------- METRICS --------

col1, col2, col3 = st.columns(3)

col1.metric("Registered Students", len(students))
col2.metric("Performance Records", len(performance))
col3.metric("Resume Analyses", len(resumes))

st.divider()

# -------- STUDENT DETAILS --------

st.subheader("👨‍🎓 Registered Students")

if students:
    st.dataframe(
        pd.DataFrame([dict(row) for row in students]),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No students registered yet.")

st.divider()

# -------- PERFORMANCE DETAILS --------

st.subheader("📊 Student Performance")

if performance:
    st.dataframe(
        pd.DataFrame([dict(row) for row in performance]),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No performance records available.")

st.divider()

# -------- RESUME DETAILS --------

st.subheader("📄 Resume Analysis")

if resumes:
    resume_records = []

    for row in resumes:
        resume_records.append({
            "Student Email": row["student_email"],
            "Filename": row["filename"],
            "Score": row["score"],
            "Analysis": row["analysis"],
            "Date": row["created_at"]
        })

    st.dataframe(
        pd.DataFrame(resume_records),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No resume analyses available.")

st.divider()

st.caption("Pathnova | Admin Control Panel")