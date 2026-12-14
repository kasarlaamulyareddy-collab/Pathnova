import streamlit as st
import pandas as pd
from services.student_service import list_students
from services.performance_service import (
    add_performance,
    get_performance,
    analyze_performance
)

st.set_page_config(
    page_title="Performance Analyzer | Pathnova",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background: #FFFDF2;
    color: #45404A;
}

[data-testid="stSidebar"] {
    background: #F8F5FF;
}

h1, h2, h3 {
    color: #51475A !important;
}

[data-testid="stMetric"] {
    background: #FFF8DF;
    border: 1px solid #F3EBCF;
    border-radius: 15px;
    padding: 18px;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #FFFFFF;
    border: 1px solid #EEE5EF;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF;
    border-radius: 10px;
}

.stButton > button {
    background: #FCECF2;
    color: #745A6A;
    border: 1px solid #F0DCE8;
    border-radius: 10px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #F4EAFB;
    color: #65577D;
    border-color: #E5D7F1;
}

[data-testid="stDataFrame"] {
    border: 1px solid #F0EAF0;
    border-radius: 12px;
}

hr {
    border-color: #F1EAF0;
}
</style>
""", unsafe_allow_html=True)
st.title("📊 Student Performance Analyzer")
st.caption("Track academic progress, identify strengths and improve learning outcomes.")

students = list_students()

if not students:
    st.info("No students registered yet. Register students through Student Management first.")
    st.stop()

student_options = {
    f"{s['name']} ({s['email']})": s['email']
    for s in students
}

selected = st.selectbox(
    "Select Student",
    list(student_options.keys())
)
email = student_options[selected]

st.divider()

st.subheader("➕ Add Academic Performance")

with st.form("performance_form"):
    col1, col2 = st.columns(2)

    with col1:
        subject = st.text_input("Subject Name")
        marks = st.number_input(
            "Marks (out of 100)",
            min_value=0.0,
            max_value=100.0,
            step=1.0
        )

    with col2:
        semester = st.selectbox(
            "Semester",
            [f"Semester {i}" for i in range(1, 9)]
        )

    submitted = st.form_submit_button(
        "Save Performance",
        use_container_width=True
    )

    if submitted:
        success, message = add_performance(
            email, subject, marks, semester
        )

        if success:
            st.success(message)
            st.rerun()
        else:
            st.error(message)

st.divider()

records = get_performance(email)

if records:
    df = pd.DataFrame([dict(r) for r in records])

    analysis = analyze_performance(email)

    col1, col2, col3 = st.columns(3)

    col1.metric("Average Marks", f"{analysis['average']}%")
    col2.metric("Subjects Recorded", analysis["total_subjects"])
    col3.metric("Performance Status", analysis["status"])

    st.subheader("📈 Subject-wise Performance")

    subject_chart = (
        df.groupby("subject")["marks"]
        .mean()
        .reset_index()
    )

    st.bar_chart(
        subject_chart.set_index("subject")
    )

    st.subheader("📋 Performance Records")

    st.dataframe(
        df[["subject", "marks", "semester", "created_at"]],
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💪 Strong Subjects")
        if analysis["strong_subjects"]:
            for subject in analysis["strong_subjects"]:
                st.success(subject)
        else:
            st.write("No strong subjects identified yet.")

    with col2:
        st.subheader("🎯 Subjects to Improve")
        if analysis["weak_subjects"]:
            for subject in analysis["weak_subjects"]:
                st.warning(subject)
        else:
            st.write("No subjects below the improvement threshold.")

    st.subheader("💡 Recommendations")

    for recommendation in analysis["recommendations"]:
        st.info(recommendation)

else:
    st.info("No performance records for this student yet. Add marks above to begin.")
st.subheader("Delete Performance Record")

records = get_performance(st.session_state.get("selected_student_email", ""))

if records:
    record_options = {
        f"{r['subject']} - {r['marks']} marks (ID: {r['id']})": r['id']
        for r in records
    }

    selected_record = st.selectbox(
        "Select record to delete",
        list(record_options.keys())
    )
from services.performance_service import remove_performance
if st.button("Delete Selected Record"):
    success, message = remove_performance(
            record_options[selected_record]
        )
    if success:
            st.success(message)
            st.rerun()
    else:
            st.error(message)
else:
    st.info("No performance records found.")