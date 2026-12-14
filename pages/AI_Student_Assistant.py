import streamlit as st

from services.ai_service import get_ai_response
from services.student_service import list_students
from services.performance_service import analyze_performance

st.set_page_config(
    page_title="AI Student Assistant | Pathnova",
    page_icon="🤖",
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

st.title("🤖 Pathnova AI Student Assistant")
st.caption("Your academic, technical learning and career development assistant.")

students = list_students()

student_email = None
student_context = ""

if students:
    student_options = {
        f"{s['name']} ({s['email']})": s
        for s in students
    }

    selected = st.selectbox(
        "Choose your student profile",
        list(student_options.keys())
    )

    student = student_options[selected]
    student_email = student["email"]

    student_context = f"""
    Name: {student['name']}
    Branch: {student['branch']}
    Academic Year: {student['year']}
    CGPA: {student['cgpa']}
    Skills: {student['skills']}
    Interests: {student['interests']}
    """

    performance = analyze_performance(student_email)

    student_context += f"""
    Performance status: {performance['status']}
    Average marks: {performance['average']}
    Strong subjects: {performance.get('strong_subjects', [])}
    Subjects needing improvement: {performance.get('weak_subjects', [])}
    """

else:
    st.info(
        "No student profiles available. You can still ask general questions."
    )

st.divider()

st.subheader("💬 Ask Pathnova AI")

if "assistant_messages" not in st.session_state:
    st.session_state.assistant_messages = []

for message in st.session_state.assistant_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input(
    "Ask about academics, projects, skills or careers..."
)

if question:
    st.session_state.assistant_messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Pathnova AI is thinking..."):
            answer = get_ai_response(
                question,
                context=student_context
            )

        st.markdown(answer)

    st.session_state.assistant_messages.append({
        "role": "assistant",
        "content": answer
    })

col1, col2 = st.columns(2)

with col1:
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.assistant_messages = []
        st.rerun()

with col2:
    st.caption("AI responses may need verification. Do not share passwords or sensitive personal information.")
st.caption(
    "Note: Pathnova Student Assistant provides academic guidance, "
    "engineering course information, career exploration, and learning "
    "support to help students make informed decisions about their future."
)