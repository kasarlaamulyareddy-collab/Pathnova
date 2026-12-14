import streamlit as st

st.set_page_config(
    page_title="About | CareerPath AI",
    page_icon="🌿",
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

st.markdown("""
### Discover. Explore. Understand. Build Your Future.

CareerPath AI is an engineering education and career exploration
platform designed to help students and aspiring engineers understand
the wide range of opportunities available in the engineering world.
""")

st.divider()

st.header("Our Purpose")

st.write("""
Engineering offers many disciplines, specializations and professional
opportunities. However, understanding what each field involves and
where it can lead is not always easy.

CareerPath AI brings engineering knowledge, career information and
examination resources together in one organized platform.

Our purpose is to make engineering information easier to explore,
understand and access.
""")

st.header("What You Can Explore")

sections = [
    (
        "🔬 Explore Engineering Branches",
        "Understand engineering disciplines through their subjects, "
        "technical knowledge, applications, industries and future scope."
    ),
    (
        "🧭 Engineering Explorer",
        "Explore professional career options, specializations and "
        "the responsibilities associated with different engineering roles."
    ),
    (
        "🎓 Engineering Exams",
        "Discover competitive examinations, their purposes, eligibility "
        "requirements and opportunities."
    ),
    (
        "⚖️ Compare Engineering Branches",
        "Compare different engineering disciplines and understand "
        "their similarities and differences."
    )
]

for title, description in sections:
    with st.container():
        st.markdown(
            f"""
            <div class="about-card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.divider()

st.header("Who Is This Platform For?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="about-card">
        <h3>School Students</h3>
        <p>Explore engineering disciplines and understand what
        different fields involve.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="about-card">
        <h3>Engineering Students</h3>
        <p>Discover specializations, technical career options
        and opportunities related to engineering.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="about-card">
        <h3>Graduates</h3>
        <p>Explore professional engineering roles and
        relevant competitive examinations.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.header("Our Vision")

st.markdown("""
<div class="highlight">
    <h3>Making Engineering Opportunities Easier to Understand</h3>
    <p>
    We aim to create an accessible engineering knowledge platform
    where students can explore different disciplines, understand
    professional possibilities and make informed decisions about
    their future.
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.header("Technology Behind CareerPath AI")

tech1, tech2, tech3 = st.columns(3)

with tech1:
    st.markdown("### Python")
    st.write("Core programming language.")

with tech2:
    st.markdown("### Streamlit")
    st.write("Interactive web application framework.")

with tech3:
    st.markdown("### Structured Data")
    st.write("Organized engineering and career information.")

st.divider()

st.caption("CareerPath AI | Explore Engineering. Discover Opportunities.")

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")