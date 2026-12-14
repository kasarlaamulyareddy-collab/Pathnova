import streamlit as st

from services.student_service import (
    register_student,
    list_students
)
from utils.helpers import validate_email


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Student Management | Pathnova",
    page_icon="🎓",
    layout="wide"
)


# ---------------- DESIGN ----------------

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

hr {
    border-color: #F1EAF0;
}
</style>
""", unsafe_allow_html=True)


# ---------------- PAGE HEADER ----------------

st.title("🎓 Student Management")
st.caption("Student registration and registration statistics.")


# ---------------- REGISTRATION COUNT ----------------

students = list_students()

st.metric(
    "Total Registered Students",
    len(students)
)

st.divider()


# ---------------- STUDENT REGISTRATION ----------------

st.subheader("➕ Register New Student")

with st.form("student_registration", clear_on_submit=True):

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name *")
        email = st.text_input("Email Address *")
        phone = st.text_input("Phone Number")

        branch = st.selectbox(
            "Engineering Branch",
            [
                "Electronics and Communication Engineering",
                "Computer Science and Engineering",
                "Information Technology",
                "Electrical and Electronics Engineering",
                "Mechanical Engineering",
                "Civil Engineering",
                "Artificial Intelligence and Data Science",
                "Other"
            ]
        )

    with col2:
        year = st.selectbox(
            "Academic Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )

        cgpa = st.number_input(
            "Current CGPA",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1
        )

        skills = st.text_area(
            "Technical Skills",
            placeholder="Python, C, Digital Electronics..."
        )

        interests = st.text_area(
            "Career Interests",
            placeholder="Embedded Systems, VLSI, Software..."
        )

    submitted = st.form_submit_button(
        "Register Student",
        use_container_width=True
    )

    if submitted:

        if not name.strip() or not email.strip():
            st.error("Name and email are required.")

        elif not validate_email(email):
            st.error("Please enter a valid email address.")

        else:
            data = {
                "name": name.strip(),
                "email": email.strip().lower(),
                "phone": phone,
                "branch": branch,
                "year": year,
                "cgpa": cgpa,
                "skills": skills,
                "interests": interests
            }

            success, message = register_student(data)

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)


# ---------------- PRIVACY NOTICE ----------------

st.divider()

st.caption(
    "🔒 Student records are stored securely. "
    "Individual student information is not displayed here."
)