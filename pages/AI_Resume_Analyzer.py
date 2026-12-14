import streamlit as st

from services.resume_service import (
    extract_resume_text,
    analyze_resume,
    save_resume_analysis
)
from services.ai_service import review_resume_with_ai
from services.student_service import list_students

st.set_page_config(
    page_title="AI Resume Analyzer | Pathnova",
    page_icon="📄",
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

st.title("📄 AI Resume Analyzer")
st.caption("Evaluate resume structure, identify skills and receive improvement suggestions.")

students = list_students()

if not students:
    st.warning("Register a student in Student Management before analyzing a resume.")
    st.stop()

student_options = {
    f"{s['name']} ({s['email']})": s['email']
    for s in students
}

selected_student = st.selectbox(
    "Select Student",
    list(student_options.keys())
)

student_email = student_options[selected_student]

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "txt"],
    help="Upload a PDF or text resume."
)

if uploaded_file:
    if st.button("Analyze Resume", use_container_width=True):
        try:
            resume_text = extract_resume_text(uploaded_file)

            with st.spinner("Analyzing resume..."):
                analysis = analyze_resume(resume_text)

            saved = save_resume_analysis(
                student_email,
                uploaded_file.name,
                analysis
            )

            st.session_state["resume_analysis"] = analysis
            st.session_state["resume_text"] = resume_text

            if saved:
                st.success("Resume analysis completed and saved.")
            else:
                st.error("Could not save the analysis. Check the student registration.")

        except ValueError as error:
            st.error(str(error))
        except Exception as error:
            st.error(f"Analysis failed: {error}")

analysis = st.session_state.get("resume_analysis")

if analysis:
    st.divider()
    st.subheader("📊 Resume Analysis Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Resume Structure Score", f"{analysis['score']}/100")
    col2.metric("Detected Skills", len(analysis["skills"]))
    col3.metric("Sections Found", len(analysis["sections"]))

    st.subheader("✅ Detected Sections")

    if analysis["sections"]:
        st.write(", ".join(analysis["sections"]))
    else:
        st.info("No standard sections detected.")

    st.subheader("🧠 Detected Skills")

    if analysis["skills"]:
        st.write(" • ".join(analysis["skills"]))
    else:
        st.info("No listed skills detected.")

    st.subheader("⚠️ Missing Sections")

    if analysis["missing_sections"]:
        for section in analysis["missing_sections"]:
            st.warning(section)
    else:
        st.success("All main resume sections were detected.")

    st.subheader("💡 Improvement Suggestions")

    for suggestion in analysis["suggestions"]:
        st.info(suggestion)

    st.divider()
    st.subheader("✨ Detailed AI Review")

    if st.button("Generate AI Resume Feedback"):
        with st.spinner("Generating detailed feedback..."):
            feedback = review_resume_with_ai(
                st.session_state["resume_text"]
            )

        st.session_state["resume_feedback"] = feedback

    feedback = st.session_state.get("resume_feedback")

    if feedback:
        st.markdown(feedback)

    st.caption(
        "The structure score is a basic automated indicator, "
        "not an official ATS score or a guarantee of interview selection."
    )