import streamlit as st

st.set_page_config(
    page_title="Engineering Exams | CareerPath AI",
    page_icon="🎓",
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

# EXAM DATABASE
exams = [
    {
        "name": "GATE",
        "full": "Graduate Aptitude Test in Engineering",
        "category": "Higher Studies and Recruitment",
        "purpose": "Admission to postgraduate engineering programmes and recruitment opportunities in participating organisations.",
        "disciplines": "CSE, ECE, EEE, Mechanical, Civil, Aerospace, Biotechnology, Data Science and other available papers.",
        "eligibility": "Eligible undergraduate students in the third year or higher of a qualifying degree, as well as eligible graduates. Check the current brochure.",
        "stages": "Computer-Based Test (CBT). The paper generally includes General Aptitude and subject-specific questions.",
        "career": "M.Tech, research, doctoral study and certain recruitment opportunities where GATE scores are accepted.",
        "website": "https://gate2027.iitm.ac.in/"
    },
    {
        "name": "UPSC ESE / IES",
        "full": "Engineering Services Examination",
        "category": "Central Government Engineering Services",
        "purpose": "Recruitment to engineering services and posts in participating central government departments.",
        "disciplines": "Civil, Mechanical, Electrical, and Electronics & Telecommunication Engineering.",
        "eligibility": "An engineering degree or an accepted equivalent qualification, subject to the official notification and applicable conditions.",
        "stages": "Stage I: Preliminary examination. Stage II: Main examination. Stage III: Personality Test / Interview.",
        "career": "Engineering services in participating government departments and organisations.",
        "website": "https://upsc.gov.in/"
    },
    {
        "name": "ISRO Scientist / Engineer",
        "full": "Indian Space Research Organisation Recruitment",
        "category": "Space Research and Government Recruitment",
        "purpose": "Recruitment of scientists and engineers for space research, satellite systems, launch vehicles and related technologies.",
        "disciplines": "Electronics, Mechanical, Computer Science, Electrical and other disciplines according to vacancies.",
        "eligibility": "Degree and academic requirements depend on the advertised post.",
        "stages": "Depending on the recruitment notification, selection may involve academic screening, a written test, GATE-based shortlisting and/or an interview.",
        "career": "Spacecraft systems, launch vehicles, satellite communication, propulsion, software and research.",
        "website": "https://www.isro.gov.in/Careers.html"
    },
    {
        "name": "DRDO Recruitment",
        "full": "Defence Research and Development Organisation",
        "category": "Defence Research and Technology",
        "purpose": "Recruitment for scientific, engineering and technical positions in defence research and development.",
        "disciplines": "Electronics, Electrical, Mechanical, Computer Science, Aerospace and other disciplines according to vacancies.",
        "eligibility": "Scientist, technical and other posts have different educational qualifications and age requirements.",
        "stages": "Scientist recruitment may use GATE scores and interviews or another notified method. Technical staff recruitment follows its own selection process.",
        "career": "Defence electronics, radar, communication, materials, aerospace systems, computing and research.",
        "website": "https://www.drdo.gov.in/"
    },
    {
        "name": "BARC OCES / DGFS",
        "full": "Bhabha Atomic Research Centre Training Schemes",
        "category": "Nuclear Science and Engineering",
        "purpose": "Training and career pathways for eligible engineering and science graduates in the Department of Atomic Energy.",
        "disciplines": "Eligible engineering and science disciplines specified in the annual programme brochure.",
        "eligibility": "Academic qualifications, discipline requirements and other conditions are specified in the annual OCES/DGFS brochure.",
        "stages": "Selection routes may include an online examination and/or GATE score-based shortlisting, followed by an interview, as specified in the brochure.",
        "career": "Nuclear engineering, reactor technology, instrumentation, materials, electronics and scientific research.",
        "website": "https://www.barc.gov.in/"
    },
    {
        "name": "SSC JE",
        "full": "Staff Selection Commission Junior Engineer Examination",
        "category": "Central Government Technical Recruitment",
        "purpose": "Recruitment to Junior Engineer posts in participating government departments and organisations.",
        "disciplines": "Civil, Mechanical and Electrical Engineering, as specified in the notification.",
        "eligibility": "Relevant engineering diploma or degree requirements vary by post and department.",
        "stages": "Computer-Based Examination Paper I and Paper II, followed by document verification and other prescribed checks.",
        "career": "Junior Engineer roles in government infrastructure, construction, maintenance and engineering departments.",
        "website": "https://ssc.gov.in/"
    },
    {
        "name": "RRB JE",
        "full": "Railway Recruitment Board Junior Engineer Examination",
        "category": "Railway Technical Recruitment",
        "purpose": "Recruitment to technical and engineering posts in Indian Railways.",
        "disciplines": "Civil, Mechanical, Electrical, Electronics, Computer-related and other notified technical disciplines.",
        "eligibility": "Relevant diploma or engineering degree requirements depend on the notified post.",
        "stages": "The recruitment process generally includes CBT 1 and CBT 2, followed by document verification and medical examination. Check the specific notification.",
        "career": "Railway infrastructure, rolling stock, electrical systems, signalling, maintenance and technical operations.",
        "website": "https://www.rrbcdg.gov.in/"
    },
    {
        "name": "State Assistant Engineer",
        "full": "State Public Service Commission / Recruitment Board AE Examinations",
        "category": "State Government Engineering Recruitment",
        "purpose": "Recruitment to Assistant Engineer positions in state government departments.",
        "disciplines": "Civil, Mechanical, Electrical and other disciplines depending on the state and vacancy.",
        "eligibility": "Relevant engineering degree and other conditions specified by the recruiting state authority.",
        "stages": "Written examination, interview or other selection stages depending on the state recruitment notification.",
        "career": "Public works, water resources, electricity, municipal engineering and state infrastructure projects.",
        "website": "https://www.india.gov.in/"
    }
]

# SEARCH AND FILTER
st.subheader("Explore Engineering Examinations")

search = st.text_input(
    "Search examinations",
    placeholder="Example: GATE, ISRO, SSC JE..."
)

categories = ["All"] + sorted(set(exam["category"] for exam in exams))

selected_category = st.selectbox(
    "Filter by examination category",
    categories
)

filtered_exams = []

for exam in exams:
    matches_search = (
        search.lower() in exam["name"].lower()
        or search.lower() in exam["full"].lower()
        or search.lower() in exam["disciplines"].lower()
    )

    matches_category = (
        selected_category == "All"
        or exam["category"] == selected_category
    )

    if matches_search and matches_category:
        filtered_exams.append(exam)

st.write("")

# DISPLAY EXAMINATIONS
if not filtered_exams:
    st.warning("No examinations found. Try another search.")
else:
    st.caption(f"{len(filtered_exams)} examinations found.")

    for exam in filtered_exams:
        with st.expander(
            f"{exam['name']} — {exam['full']}",
            expanded=False
        ):
            st.markdown(
                f"<p class='exam-tag'>{exam['category']}</p>",
                unsafe_allow_html=True
            )

            st.markdown("**Purpose of the examination**")
            st.write(exam["purpose"])

            st.markdown("**Relevant engineering disciplines**")
            st.write(exam["disciplines"])

            st.markdown("**Eligibility**")
            st.write(exam["eligibility"])

            st.markdown("**Examination and selection process**")
            st.write(exam["stages"])

            st.markdown("**Career opportunities**")
            st.write(exam["career"])

            st.link_button(
                "Visit Official Website ↗",
                exam["website"],
                use_container_width=True
            )

# FOOTER
st.divider()

st.markdown("""
<div style="text-align:center;color:#416B55;padding:15px;">
    CareerPath AI | Engineering Examinations
    <br>
    Explore. Understand. Build Your Future.
</div>
""", unsafe_allow_html=True)