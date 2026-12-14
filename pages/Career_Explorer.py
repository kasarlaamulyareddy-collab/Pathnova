import streamlit as st
import sys
from pathlib import Path
import re

# Connect to the project's branch data
sys.path.append(str(Path(__file__).resolve().parents[1]))
from data.branches import branches

st.set_page_config(
    page_title="Career Explorer | CareerPath AI",
    page_icon="🌿",
    layout="wide"
)

# ---------------- PAGE DESIGN ----------------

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

# ---------------- BRANCH SELECTION ----------------

st.markdown('<div class="section-title">Explore Engineering Domains</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">'
    'Choose an engineering domain to explore its specializations, '
    'career pathways, industries and future opportunities.'
    '</div>',
    unsafe_allow_html=True
)

branch_names = list(branches.keys())

if "selected_engineering_branch" not in st.session_state:
    st.session_state.selected_engineering_branch = branch_names[0]

# Display branches as clickable cards
branch_columns = st.columns(2)

for index, branch_name in enumerate(branch_names):
    with branch_columns[index % 2]:
        st.markdown('<div class="branch-button">', unsafe_allow_html=True)

        if st.button(
            f"✦  {branch_name}",
            key=f"branch_select_{index}",
            use_container_width=True
        ):
            st.session_state.selected_engineering_branch = branch_name

        st.markdown('</div>', unsafe_allow_html=True)

selected_branch = st.session_state.selected_engineering_branch
data = branches[selected_branch]

st.markdown("---")

# The selected branch's detailed explorer content continues below.
# ---------------- HELPER FUNCTIONS ----------------

def as_list(value):
    """Convert text or a list into a safe display list."""
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return list(value.items())
    return list(value)


def clean_role(role):
    """Separate a job title from its description."""
    if isinstance(role, (tuple, list)) and len(role) >= 2:
        return str(role[0]), str(role[1])

    role = str(role)

    for separator in [" – ", " — ", " - ", ": "]:
        if separator in role:
            parts = role.split(separator, 1)
            return parts[0].strip(), parts[1].strip()

    return role, "Explore the responsibilities and skills associated with this role."


def show_list_cards(items, empty_message):
    items = as_list(items)

    if not items:
        st.info(empty_message)
        return

    columns = st.columns(2)

    for index, item in enumerate(items):
        with columns[index % 2]:
            if isinstance(item, tuple) and len(item) == 2:
                heading, description = item
            else:
                heading = str(item)
                description = ""

            st.markdown(
                f"""
                <div class="info-card">
                    <h3>✦ {heading}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# ---------------- SELECTED BRANCH OVERVIEW ----------------

st.markdown(
    f'<div class="section-title">{selected_branch}</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Your selected engineering domain — explore its knowledge areas, '
    'career options and professional opportunities.'
    '</div>',
    unsafe_allow_html=True
)

overview = data.get("overview", "Explore this engineering domain and its career opportunities.")

st.markdown(
    f"""
    <div class="info-card">
        <h3>🌿 About This Engineering Domain</h3>
        <p>{overview}</p>
    </div>
    """,
    unsafe_allow_html=True
)

specializations = data.get("specializations", {})
career_options = data.get("career_options", {})

if isinstance(specializations, dict):
    specialization_count = len(specializations)
else:
    specialization_count = len(as_list(specializations))

role_count = 0
if isinstance(career_options, dict):
    for role_group in career_options.values():
        role_count += len(as_list(role_group))
else:
    role_count = len(as_list(career_options))

industry_count = len(as_list(data.get("industries", [])))

metric1, metric2, metric3 = st.columns(3)

metric1.metric("Specializations", specialization_count)
metric2.metric("Career role entries", role_count)
metric3.metric("Industry areas", industry_count)

# ---------------- CAREER EXPLORER TABS ----------------

st.markdown("---")

st.markdown(
    '<div class="section-title">Explore This Career Domain</div>',
    unsafe_allow_html=True
)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🎯 Specializations",
    "💼 Job Roles",
    "🧠 Skills & Knowledge",
    "🏭 Industries",
    "🌍 Applications",
    "🚀 Future Scope"
])

# ---------------- TAB 1: SPECIALIZATIONS ----------------

with tab1:
    st.markdown("### Specialization Pathways")
    st.write(
        "Explore the focused areas within this engineering domain. "
        "Each specialization develops a different set of technical skills."
    )

    show_list_cards(
        specializations,
        "Specialization information has not been added for this branch yet."
    )

# ---------------- TAB 2: JOB ROLES ----------------

with tab2:
    st.markdown("### Professional Job Roles")
    st.write(
        "Discover the types of professional roles available across "
        "different technical and industrial environments."
    )

    if isinstance(career_options, dict):
        for category, roles in career_options.items():
            st.markdown(f"#### {category}")

            for role in as_list(roles):
                role_title, role_description = clean_role(role)

                with st.expander(f"💼 {role_title}"):
                    st.write(role_description)

    else:
        for role in as_list(career_options):
            role_title, role_description = clean_role(role)

            with st.expander(f"💼 {role_title}"):
                st.write(role_description)

# ---------------- TAB 3: SKILLS & KNOWLEDGE ----------------

with tab3:
    st.markdown("### Knowledge and Technical Skills")

    st.markdown("#### Core Engineering Theory")
    st.write(data.get("theory", "Information will be added soon."))

    st.markdown("#### Technical Knowledge")
    show_list_cards(
        data.get("technical_knowledge", []),
        "Technical knowledge information will be added soon."
    )

    st.markdown("#### Important Subjects")
    show_list_cards(
        data.get("subjects", []),
        "Subject information will be added soon."
    )

    st.markdown("#### Mathematics Required")
    show_list_cards(
        data.get("mathematics", []),
        "Mathematics information will be added soon."
    )

# ---------------- TAB 4: INDUSTRIES ----------------

with tab4:
    st.markdown("### Industries and Workplaces")
    st.write(
        "Explore the sectors where professionals from this engineering "
        "domain contribute their knowledge and technical expertise."
    )

    show_list_cards(
        data.get("industries", []),
        "Industry information will be added soon."
    )

# ---------------- TAB 5: APPLICATIONS ----------------

with tab5:
    st.markdown("### Real-World Applications")
    st.write(
        "See how engineering concepts are applied in products, "
        "systems, infrastructure and technology."
    )

    show_list_cards(
        data.get("applications", []),
        "Application information will be added soon."
    )

# ---------------- TAB 6: FUTURE SCOPE ----------------

with tab6:
    st.markdown("### Future Scope and Emerging Opportunities")

    future_scope = data.get(
        "future_scope",
        "Future opportunities information will be added soon."
    )

    if isinstance(future_scope, str):
        st.markdown(
            f"""
            <div class="info-card">
                <p>{future_scope}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        show_list_cards(
            future_scope,
            "Future scope information will be added soon."
        )

    st.markdown("#### Career Development")

    st.write(
        "Career growth depends on developing strong fundamentals, "
        "building practical skills, completing relevant projects, "
        "gaining experience and continuing to learn as technology evolves."
    )

# ---------------- BOTTOM NAVIGATION ----------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; padding:18px;">
        <h3 style="color:#173D32;">Your Engineering Journey Starts Here.</h3>
        <p style="color:#64756B;">
            Understand the domain. Discover the pathways. Explore the possibilities.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if st.button("← Back to Home", use_container_width=False):
    st.switch_page("app.py")