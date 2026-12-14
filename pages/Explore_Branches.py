import streamlit as st

st.set_page_config(
    page_title="Explore Branches | CareerPath AI",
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

# =====================================================
# ENGINEERING BRANCH DATABASE
# =====================================================

branches = {

"Computer Science Engineering (CSE)": {
    "category": "Computing and Software",

    "overview": """
Computer Science Engineering is the study of computation,
software systems, algorithms, computer architecture and the
design of intelligent digital technologies.

It combines mathematical reasoning, programming and engineering
principles to develop systems that process, store, communicate
and analyse information.

CSE professionals design everything from mobile applications
and operating systems to cloud platforms, databases and large-scale
distributed systems.
""",

    "theory": """
Computer science is built around the idea of representing
information and designing efficient procedures to process it.

An algorithm is a finite sequence of steps used to solve a problem.
Data structures organise information so that operations such as
searching, insertion and deletion can be performed efficiently.

Computer architecture explains how processors, memory and input/output
systems work together. Operating systems manage hardware resources
and provide an environment for applications.

Computer networks allow independent systems to communicate.
Database systems organise information and support reliable storage
and retrieval.

Software engineering combines design, implementation, testing,
maintenance and teamwork to develop dependable software.
""",

    "subjects": [
        "Programming in C, C++, Java or Python",
        "Data Structures and Algorithms",
        "Discrete Mathematics",
        "Digital Logic and Computer Organisation",
        "Operating Systems",
        "Database Management Systems",
        "Computer Networks",
        "Theory of Computation",
        "Compiler Design",
        "Software Engineering"
    ],

    "technical": [
        "Algorithm design and complexity analysis",
        "Object-oriented programming",
        "Database design and query processing",
        "Operating system fundamentals",
        "Network protocols and communication",
        "Software architecture and testing",
        "Version control and collaborative development"
    ],

    "mathematics": """
Mathematics is fundamental to computer science.

Discrete mathematics supports logic, graphs, sets and algorithms.
Probability and statistics are important in data analysis and
machine learning. Linear algebra supports computer graphics and
artificial intelligence. Calculus is useful in optimisation and
scientific computing.

Algorithm analysis also uses mathematical reasoning to compare
time and memory requirements.
""",

    "applications": [
        "Banking and financial software",
        "Mobile and web applications",
        "Cloud computing platforms",
        "Operating systems",
        "Artificial intelligence systems",
        "Enterprise software",
        "Scientific computing"
    ],

    "industries": [
        "Information Technology",
        "Software Product Companies",
        "Banking and FinTech",
        "Telecommunications",
        "Healthcare Technology",
        "E-commerce",
        "Research and Education"
    ],

    "specializations": [
        "Software Engineering",
        "Cloud Computing",
        "Computer Networks",
        "Distributed Systems",
        "Artificial Intelligence",
        "Human-Computer Interaction",
        "Database Systems",
        "Computer Architecture"
    ],

    "roles": [
        "Software Engineer",
        "Backend Developer",
        "Frontend Developer",
        "Full Stack Developer",
        "Systems Engineer",
        "Database Engineer",
        "Cloud Engineer",
        "Computer Systems Researcher"
    ],

    "future": """
Future opportunities include distributed computing, secure software,
edge computing, quantum computing research, intelligent automation
and large-scale AI infrastructure. Reliable software, privacy and
cybersecurity will remain important across industries.
"""
},

"Electronics & Communication Engineering (ECE)": {
    "category": "Electronics and Communication",

    "overview": """
Electronics and Communication Engineering deals with electronic
circuits, semiconductor devices, signal processing and communication
systems.

ECE engineers design and analyse systems that generate, process,
transmit and receive electrical signals.

The field connects electronics hardware with communication,
embedded computing, semiconductor technology and wireless networks.
""",

    "theory": """
Electronic systems use semiconductor devices and circuits to control
electrical signals.

Diodes and transistors form the foundation of electronic circuits.
Amplifiers increase signal strength, while oscillators generate
periodic signals. Digital circuits process information using binary
logic.

Communication engineering studies how information is represented
and transmitted through a medium. Modulation allows information
to be carried by a suitable carrier signal.

Signal processing studies the mathematical representation,
transformation and filtering of signals. It is used in audio,
image, radar and communication systems.

Semiconductor design, integrated circuits and embedded systems
connect electronic theory to practical products.
""",

    "subjects": [
        "Electronic Devices and Circuits",
        "Analog Electronics",
        "Digital Electronics",
        "Signals and Systems",
        "Analog and Digital Communication",
        "Electromagnetic Theory",
        "Microprocessors and Microcontrollers",
        "Control Systems",
        "VLSI Design",
        "Embedded Systems"
    ],

    "technical": [
        "Semiconductor device operation",
        "Analog and digital circuit design",
        "Signal analysis and filtering",
        "Communication system fundamentals",
        "Microcontroller programming",
        "PCB design and testing",
        "Digital hardware description languages"
    ],

    "mathematics": """
ECE uses differential equations, complex numbers, calculus,
linear algebra, probability and Fourier analysis.

Calculus helps analyse changing electrical signals. Complex numbers
are used in AC circuit analysis. Fourier methods explain frequency
components of signals. Probability supports communication and
noise analysis.

Linear algebra is useful in signal processing, control systems
and antenna array analysis.
""",

    "applications": [
        "Mobile communication networks",
        "Satellite communication",
        "Medical electronic equipment",
        "Radar and navigation systems",
        "Semiconductor chips",
        "Consumer electronics",
        "Automotive electronics",
        "Internet of Things devices"
    ],

    "industries": [
        "Semiconductor and Chip Design",
        "Telecommunications",
        "Defence and Aerospace",
        "Consumer Electronics",
        "Automotive Electronics",
        "Medical Devices",
        "Embedded Systems"
    ],

    "specializations": [
        "VLSI Design",
        "Embedded Systems",
        "RF and Microwave Engineering",
        "Communication Systems",
        "Signal Processing",
        "Antenna Engineering",
        "Electronic Circuit Design",
        "IoT Systems"
    ],

    "roles": [
        "VLSI Design Engineer",
        "Embedded Systems Engineer",
        "Electronics Design Engineer",
        "RF Engineer",
        "Communication Engineer",
        "Signal Processing Engineer",
        "FPGA Engineer",
        "Hardware Validation Engineer"
    ],

    "future": """
The growth of 5G and future 6G research, semiconductor manufacturing,
advanced sensors, satellite connectivity, automotive electronics
and intelligent embedded devices creates opportunities for ECE
graduates. Chip design and hardware-software integration are
important emerging areas.
"""
},

"Electrical & Electronics Engineering (EEE)": {
    "category": "Electrical and Energy Systems",

    "overview": """
Electrical and Electronics Engineering studies electrical energy,
power generation, transmission, distribution, electrical machines
and power electronic systems.

EEE engineers develop systems that generate electricity, convert
electrical energy into useful forms and distribute power safely
and efficiently.

The field also covers renewable energy, industrial automation
and modern electric transportation.
""",

    "theory": """
Electrical engineering is based on the behaviour of voltage,
current, resistance, power and energy.

Circuit theory explains how electrical components interact.
Electrical machines convert energy between electrical and
mechanical forms. Transformers change voltage levels, while
motors convert electrical energy into motion.

Power systems include generators, transformers, transmission
lines, substations and distribution networks.

Power electronics uses semiconductor switching devices to control
electrical power. Control systems regulate the behaviour of machines
and industrial processes.
""",

    "subjects": [
        "Electrical Circuit Theory",
        "Electrical Machines",
        "Power Systems",
        "Power Electronics",
        "Control Systems",
        "Electrical Measurements",
        "Analog and Digital Electronics",
        "Renewable Energy Systems",
        "Electrical Drives",
        "Switchgear and Protection"
    ],

    "technical": [
        "Circuit analysis",
        "AC and DC machine operation",
        "Power generation and distribution",
        "Electrical protection systems",
        "Power converter design",
        "Motor control",
        "Electrical equipment testing"
    ],

    "mathematics": """
EEE uses calculus, differential equations, complex numbers,
linear algebra and numerical methods.

Complex numbers are important in AC circuit calculations.
Differential equations help model electrical machines and control
systems. Numerical methods support power system analysis and
engineering simulations.
""",

    "applications": [
        "Electricity generation",
        "Power transmission and distribution",
        "Solar and wind power systems",
        "Electric vehicles",
        "Industrial motor drives",
        "Smart grids",
        "Electrical protection systems"
    ],

    "industries": [
        "Power Generation",
        "Renewable Energy",
        "Electric Vehicle Industry",
        "Electrical Equipment Manufacturing",
        "Industrial Automation",
        "Power Distribution",
        "Energy Research"
    ],

    "specializations": [
        "Power Systems",
        "Power Electronics",
        "Electrical Machines",
        "Renewable Energy",
        "Electric Drives",
        "Smart Grid Technology",
        "Control Engineering"
    ],

    "roles": [
        "Electrical Design Engineer",
        "Power Systems Engineer",
        "Power Electronics Engineer",
        "Electrical Maintenance Engineer",
        "Renewable Energy Engineer",
        "Control Systems Engineer",
        "Electrical Testing Engineer"
    ],

    "future": """
Future developments include smart grids, energy storage,
electric vehicle charging, renewable energy integration,
high-efficiency converters and intelligent power management.
Modern power systems increasingly combine electrical engineering
with digital monitoring and automation.
"""
},

"Mechanical Engineering": {
    "category": "Mechanical and Manufacturing",

    "overview": """
Mechanical Engineering is concerned with the design, analysis,
manufacturing and maintenance of machines and mechanical systems.

It applies principles of mechanics, materials, thermodynamics
and fluid behaviour to develop products and machines.

Mechanical engineers work on systems ranging from engines and
industrial machines to robots, vehicles and energy equipment.
""",

    "theory": """
Mechanics studies the behaviour of bodies under forces.
Statics deals with bodies in equilibrium, while dynamics studies
motion and the forces associated with it.

Thermodynamics explains heat, work and energy conversion.
Fluid mechanics studies liquids and gases at rest and in motion.

Manufacturing engineering deals with processes used to produce
components, including machining, casting, welding and additive
manufacturing.

Machine design combines strength of materials, motion analysis,
material selection and safety factors to create reliable equipment.
""",

    "subjects": [
        "Engineering Mechanics",
        "Strength of Materials",
        "Thermodynamics",
        "Fluid Mechanics",
        "Manufacturing Technology",
        "Machine Design",
        "Heat Transfer",
        "Theory of Machines",
        "CAD and CAM",
        "Industrial Engineering"
    ],

    "technical": [
        "Mechanical component design",
        "Stress and deformation analysis",
        "Manufacturing process selection",
        "Thermal system analysis",
        "Fluid flow analysis",
        "Computer-aided design",
        "Production planning and quality control"
    ],

    "mathematics": """
Mechanical engineering uses calculus, differential equations,
geometry, linear algebra and numerical methods.

Calculus and differential equations are used in motion, heat
transfer and fluid flow. Geometry supports engineering drawing
and design. Numerical methods help solve complex engineering
problems through simulation.
""",

    "applications": [
        "Automobile engines and transmissions",
        "Industrial production machinery",
        "Robotic mechanisms",
        "Heating and cooling systems",
        "Aircraft mechanical systems",
        "Power plants",
        "Manufacturing equipment"
    ],

    "industries": [
        "Automotive",
        "Aerospace",
        "Manufacturing",
        "Energy",
        "Heavy Engineering",
        "Robotics",
        "Industrial Equipment"
    ],

    "specializations": [
        "Automotive Engineering",
        "Thermal Engineering",
        "Design Engineering",
        "Manufacturing Engineering",
        "Robotics",
        "Mechatronics",
        "Industrial Engineering",
        "HVAC Engineering"
    ],

    "roles": [
        "Mechanical Design Engineer",
        "Production Engineer",
        "Automotive Engineer",
        "Thermal Engineer",
        "Manufacturing Engineer",
        "Robotics Engineer",
        "Quality Engineer"
    ],

    "future": """
Advanced manufacturing, industrial robotics, electric vehicles,
additive manufacturing, digital twins and energy-efficient
mechanical systems are important growth areas. Mechanical
engineering increasingly works with electronics and software.
"""
},

"Civil Engineering": {
    "category": "Infrastructure and Construction",

    "overview": """
Civil Engineering deals with the planning, design, construction
and maintenance of infrastructure.

It includes buildings, bridges, roads, dams, water supply systems
and transportation networks.

Civil engineers ensure that infrastructure is safe, functional,
durable and suitable for the environment and the people using it.
""",

    "theory": """
Structural engineering analyses how structures carry loads.
Engineers calculate forces, bending moments, shear forces,
deflections and stresses to ensure structural safety.

Geotechnical engineering studies soil and rock behaviour and
their interaction with foundations.

Transportation engineering plans roads, traffic systems,
railways and other transport infrastructure.

Environmental and water resources engineering address water
supply, drainage, wastewater treatment, flood management
and environmental protection.

Construction management coordinates materials, labour, cost,
time and safety during infrastructure projects.
""",

    "subjects": [
        "Engineering Mechanics",
        "Strength of Materials",
        "Structural Analysis",
        "Concrete Technology",
        "Geotechnical Engineering",
        "Surveying",
        "Fluid Mechanics",
        "Transportation Engineering",
        "Environmental Engineering",
        "Construction Management"
    ],

    "technical": [
        "Structural load analysis",
        "Foundation design",
        "Construction material testing",
        "Land surveying",
        "Estimation and cost analysis",
        "Transportation planning",
        "Water resource management"
    ],

    "mathematics": """
Civil engineering uses geometry, trigonometry, calculus,
differential equations and statistics.

Geometry and trigonometry are important in surveying and design.
Calculus supports structural and fluid analysis. Statistics helps
in quality control, material testing and risk analysis.
""",

    "applications": [
        "Residential and commercial buildings",
        "Bridges and highways",
        "Railway infrastructure",
        "Dams and reservoirs",
        "Water treatment plants",
        "Urban drainage systems",
        "Smart city infrastructure"
    ],

    "industries": [
        "Construction",
        "Infrastructure Development",
        "Government Public Works",
        "Transportation",
        "Water Resources",
        "Environmental Engineering",
        "Real Estate Development"
    ],

    "specializations": [
        "Structural Engineering",
        "Geotechnical Engineering",
        "Transportation Engineering",
        "Environmental Engineering",
        "Water Resources Engineering",
        "Construction Management",
        "Surveying and Geomatics"
    ],

    "roles": [
        "Structural Engineer",
        "Site Engineer",
        "Civil Design Engineer",
        "Geotechnical Engineer",
        "Transportation Engineer",
        "Quantity Surveyor",
        "Construction Project Engineer"
    ],

    "future": """
Sustainable construction, smart infrastructure, resilient cities,
advanced construction materials, digital surveying and
Building Information Modelling are developing areas.
Climate-resilient infrastructure is also becoming increasingly
important.
"""
},
"Artificial Intelligence & Machine Learning (AI/ML)": {
    "category": "Intelligent Computing",

    "overview": """
Artificial Intelligence is the field of developing computer systems
that perform tasks associated with intelligent behaviour.
Machine Learning is a major area of AI in which systems learn
patterns from data.

AI/ML combines computer science, mathematics, statistics and
domain knowledge to develop predictive and intelligent systems.

It is an interdisciplinary area that can be studied through
different engineering and computing pathways.
""",

    "theory": """
Traditional programming uses explicitly written rules.
Machine learning instead uses data and algorithms to identify
patterns and make predictions.

Supervised learning uses labelled examples. Unsupervised learning
finds patterns in data without labelled outputs. Reinforcement
learning studies how an agent learns through interactions and
feedback.

Neural networks consist of connected computational units that
learn representations from data. Deep learning uses multiple
network layers for complex tasks such as image recognition,
speech processing and language understanding.

Model training adjusts parameters to reduce a defined error
or loss function. Evaluation tests whether the model generalises
to previously unseen data.
""",

    "subjects": [
        "Programming with Python",
        "Linear Algebra",
        "Probability and Statistics",
        "Calculus",
        "Data Structures and Algorithms",
        "Database Systems",
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Computer Vision"
    ],

    "technical": [
        "Data preparation and feature engineering",
        "Supervised and unsupervised learning",
        "Model training and evaluation",
        "Neural network fundamentals",
        "Statistical reasoning",
        "Model deployment fundamentals",
        "Responsible AI and model evaluation"
    ],

    "mathematics": """
Mathematics is central to AI and machine learning.

Linear algebra represents datasets and neural network operations.
Calculus supports optimisation and gradient-based learning.
Probability and statistics support uncertainty, inference and
model evaluation. Discrete mathematics supports algorithms and
logical reasoning.
""",

    "applications": [
        "Image and speech recognition",
        "Medical image analysis",
        "Predictive maintenance",
        "Recommendation systems",
        "Language technologies",
        "Fraud detection",
        "Industrial automation"
    ],

    "industries": [
        "Information Technology",
        "Healthcare",
        "Finance",
        "Automotive",
        "Manufacturing",
        "Agriculture Technology",
        "Research and Robotics"
    ],

    "specializations": [
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Computer Vision",
        "Robotics and Intelligent Systems",
        "Reinforcement Learning",
        "Generative AI"
    ],

    "roles": [
        "Machine Learning Engineer",
        "AI Engineer",
        "Computer Vision Engineer",
        "NLP Engineer",
        "AI Research Engineer",
        "Robotics Engineer",
        "Applied Scientist"
    ],

    "future": """
Future opportunities include trustworthy AI, efficient machine learning,
multimodal systems, robotics, scientific AI and responsible
deployment. Engineers will need strong mathematical foundations
alongside software and domain expertise.
"""
},

"Data Science": {
    "category": "Data and Analytics",

    "overview": """
Data Science combines statistics, computing and domain knowledge
to extract useful information from data.

It involves collecting, cleaning, analysing and interpreting
data to support decisions and develop predictive models.

Data Science is interdisciplinary and connects computing,
mathematics, business and engineering applications.
""",

    "theory": """
Data science begins with data collection and preparation.
Raw data may contain missing values, inconsistent formats
and errors, so cleaning is necessary before analysis.

Exploratory data analysis uses visualisation and statistical
summaries to understand patterns and relationships.

Statistical methods support estimation, hypothesis testing
and inference. Machine learning can be used to build models
that predict outcomes or identify groups.

The final results must be interpreted and communicated clearly.
A technically accurate analysis is useful only when its
assumptions, limitations and implications are understood.
""",

    "subjects": [
        "Probability and Statistics",
        "Linear Algebra",
        "Calculus",
        "Python Programming",
        "Database Management",
        "Data Structures",
        "Data Visualisation",
        "Statistical Modelling",
        "Machine Learning",
        "Big Data Technologies"
    ],

    "technical": [
        "Data cleaning and preparation",
        "Exploratory data analysis",
        "Statistical inference",
        "Data visualisation",
        "SQL and database querying",
        "Predictive modelling",
        "Data communication and reporting"
    ],

    "mathematics": """
Probability and statistics are essential for analysing data,
measuring uncertainty and interpreting results.

Linear algebra supports data representation and machine learning.
Calculus is used in optimisation. Discrete mathematics and
algorithms help process data efficiently.
""",

    "applications": [
        "Business forecasting",
        "Healthcare analytics",
        "Customer behaviour analysis",
        "Financial risk modelling",
        "Manufacturing quality analysis",
        "Scientific research",
        "Traffic and logistics analysis"
    ],

    "industries": [
        "Banking and Finance",
        "Healthcare",
        "Retail and E-commerce",
        "Manufacturing",
        "Telecommunications",
        "Government and Research",
        "Transportation"
    ],

    "specializations": [
        "Business Analytics",
        "Statistical Data Science",
        "Big Data Analytics",
        "Predictive Analytics",
        "Data Engineering",
        "Scientific Data Analysis",
        "Decision Science"
    ],

    "roles": [
        "Data Scientist",
        "Data Analyst",
        "Data Engineer",
        "Business Intelligence Analyst",
        "Quantitative Analyst",
        "Analytics Engineer",
        "Research Data Scientist"
    ],

    "future": """
Growing data volumes, real-time analytics, privacy-preserving
analysis, automated data pipelines and AI-assisted analytics
will shape this field. Data quality and responsible interpretation
will remain essential.
"""
},

"Biotechnology": {
    "category": "Biological and Biomedical Technology",

    "overview": """
Biotechnology applies biological systems, cells and organisms
to develop products and processes useful in healthcare,
agriculture, food production and industry.

It combines biology, chemistry, engineering and technology.
Biotechnology engineers and scientists work with biological
materials and processes to solve practical problems.
""",

    "theory": """
Biotechnology uses knowledge of cells, genes, proteins,
microorganisms and biological reactions.

Molecular biology explains how genetic information is stored
and expressed. Genetic engineering involves modifying genetic
material for specific applications.

Microbiology studies microorganisms and their behaviour.
Bioprocess engineering uses controlled biological processes
to produce useful substances at different scales.

Biochemical engineering studies reactions involving biological
materials and the design of systems for their production.
""",

    "subjects": [
        "Cell Biology",
        "Molecular Biology",
        "Genetics",
        "Microbiology",
        "Biochemistry",
        "Bioprocess Engineering",
        "Genetic Engineering",
        "Immunology",
        "Bioinformatics",
        "Biostatistics"
    ],

    "technical": [
        "Biological sample analysis",
        "Laboratory techniques",
        "Microbial and cell culture concepts",
        "Molecular biology methods",
        "Bioprocess fundamentals",
        "Biological data interpretation",
        "Laboratory quality and safety principles"
    ],

    "mathematics": """
Biotechnology uses statistics, probability, calculus and
engineering calculations.

Statistics supports experimental design and biological data
interpretation. Calculus and differential equations help model
population growth, reaction rates and bioprocess systems.
""",

    "applications": [
        "Vaccine and therapeutic development",
        "Agricultural biotechnology",
        "Food processing",
        "Industrial enzymes",
        "Environmental bioremediation",
        "Genetic testing",
        "Biofuel research"
    ],

    "industries": [
        "Pharmaceuticals",
        "Healthcare",
        "Agriculture",
        "Food Technology",
        "Industrial Biotechnology",
        "Environmental Technology",
        "Biological Research"
    ],

    "specializations": [
        "Genetic Engineering",
        "Industrial Biotechnology",
        "Medical Biotechnology",
        "Agricultural Biotechnology",
        "Bioinformatics",
        "Bioprocess Engineering",
        "Environmental Biotechnology"
    ],

    "roles": [
        "Bioprocess Engineer",
        "Biotechnology Research Associate",
        "Bioinformatics Analyst",
        "Quality Control Analyst",
        "Biomedical Research Assistant",
        "Biomanufacturing Engineer"
    ],

    "future": """
Important areas include precision medicine, synthetic biology,
advanced biomanufacturing, agricultural biotechnology,
bioinformatics and sustainable biological production.
"""
},

"Aerospace Engineering": {
    "category": "Aviation and Space Technology",

    "overview": """
Aerospace Engineering deals with the design, analysis,
development and testing of aircraft and spacecraft.

Aeronautical engineering focuses on vehicles operating within
the atmosphere, while astronautical engineering focuses on
vehicles and systems used in space.

The field combines mechanics, fluid dynamics, propulsion,
materials, control systems and advanced manufacturing.
""",

    "theory": """
Aerodynamics studies how air flows around objects and creates
forces such as lift and drag. Aircraft performance depends
on aerodynamic design, propulsion, weight and stability.

Flight mechanics studies aircraft motion and stability.
Propulsion engineering examines how engines produce thrust.

Structural engineering ensures that aircraft and spacecraft
structures withstand mechanical and thermal loads.

Orbital mechanics studies the motion of spacecraft under
gravitational forces. Guidance, navigation and control systems
help vehicles follow intended paths.
""",

    "subjects": [
        "Engineering Mechanics",
        "Fluid Mechanics",
        "Aerodynamics",
        "Thermodynamics",
        "Aircraft Structures",
        "Propulsion Systems",
        "Flight Mechanics",
        "Control Systems",
        "Orbital Mechanics",
        "Aerospace Materials"
    ],

    "technical": [
        "Aerodynamic analysis",
        "Aircraft structural analysis",
        "Propulsion fundamentals",
        "Flight stability and control",
        "Computational fluid dynamics",
        "Material selection",
        "Aircraft and spacecraft systems"
    ],

    "mathematics": """
Aerospace engineering requires strong mathematics.

Calculus and differential equations model fluid flow, motion
and heat transfer. Linear algebra supports structural and
control analysis. Numerical methods are important for simulation.
Vector mathematics is used in flight mechanics and orbital motion.
""",

    "applications": [
        "Commercial aircraft",
        "Military aircraft",
        "Launch vehicles",
        "Satellites",
        "Spacecraft",
        "Uncrewed aerial systems",
        "Flight simulation"
    ],

    "industries": [
        "Aviation",
        "Space Research",
        "Defence",
        "Aircraft Manufacturing",
        "Satellite Technology",
        "Aerospace Research",
        "Uncrewed Aircraft Systems"
    ],

    "specializations": [
        "Aerodynamics",
        "Aircraft Structures",
        "Propulsion Engineering",
        "Flight Mechanics",
        "Avionics",
        "Spacecraft Engineering",
        "Guidance and Control"
    ],

    "roles": [
        "Aerospace Engineer",
        "Aerodynamics Engineer",
        "Aircraft Design Engineer",
        "Propulsion Engineer",
        "Avionics Engineer",
        "Flight Test Engineer",
        "Spacecraft Systems Engineer"
    ],

    "future": """
Future developments include reusable launch systems, satellite
constellations, electric aviation, advanced materials, autonomous
flight systems and next-generation propulsion research.
"""
},

"Cybersecurity": {
    "category": "Security and Network Technology",

    "overview": """
Cybersecurity focuses on protecting computers, networks,
applications and digital information from unauthorised access,
disruption and misuse.

It combines computing, networking, software engineering,
cryptography and risk management.

Cybersecurity is an interdisciplinary technical field that
can be entered through several engineering and computing pathways.
""",

    "theory": """
Cybersecurity begins with understanding the systems that need
protection: devices, networks, applications and information.

The CIA triad describes three important security goals:
confidentiality, integrity and availability.

Cryptography uses mathematical techniques to protect information.
Network security studies how communication systems can be protected.
Application security focuses on identifying and preventing
software weaknesses.

Identity and access management controls who can use systems
and what actions they can perform. Security monitoring helps
organisations identify unusual activity and respond to incidents.
""",

    "subjects": [
        "Computer Networks",
        "Operating Systems",
        "Programming",
        "Database Systems",
        "Computer Architecture",
        "Cryptography",
        "Network Security",
        "Information Security",
        "Secure Software Engineering",
        "Digital Forensics"
    ],

    "technical": [
        "Networking fundamentals",
        "Operating system security",
        "Secure application development",
        "Identity and access management",
        "Cryptography fundamentals",
        "Security monitoring concepts",
        "Risk assessment and security principles"
    ],

    "mathematics": """
Discrete mathematics supports logic, algorithms and cryptography.
Number theory is used in several cryptographic systems.
Probability and statistics support risk analysis and anomaly
detection. Boolean algebra is important in digital systems.
""",

    "applications": [
        "Banking security",
        "Secure communication",
        "Cloud infrastructure protection",
        "Enterprise network security",
        "Application security",
        "Digital identity protection",
        "Security operations"
    ],

    "industries": [
        "Information Technology",
        "Banking and Finance",
        "Government",
        "Defence",
        "Telecommunications",
        "Cloud Services",
        "Cybersecurity Consulting"
    ],

    "specializations": [
        "Network Security",
        "Application Security",
        "Cloud Security",
        "Digital Forensics",
        "Security Operations",
        "Cryptography",
        "Identity and Access Management"
    ],

    "roles": [
        "Cybersecurity Analyst",
        "Network Security Engineer",
        "Application Security Engineer",
        "Cloud Security Engineer",
        "Security Engineer",
        "Digital Forensics Analyst",
        "Security Architect"
    ],

    "future": """
Cloud adoption, connected devices, AI-assisted security,
secure software development, privacy engineering and
identity protection will continue to shape cybersecurity.
"""
}

}


# =====================================================
# PAGE HEADER
# =====================================================

st.title("Explore Branches")

st.write(
    "Explore engineering disciplines in depth. Understand their "
    "fundamentals, subjects, mathematics, technologies, industries "
    "and professional opportunities."
)

st.divider()


# =====================================================
# BRANCH SELECTOR
# =====================================================

branch_names = list(branches.keys())

selected_branch = st.selectbox(
    "Select an Engineering Branch",
    branch_names
)

data = branches[selected_branch]


# =====================================================
# BRANCH INTRODUCTION
# =====================================================

st.markdown(
    f"""
    <div class="branch-intro">
        <h2>{selected_branch}</h2>
        <p>{data["overview"]}</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.caption("Field category: " + data["category"])


# =====================================================
# INFORMATION TABS
# =====================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Fundamentals & Theory",
    "Subjects & Skills",
    "Mathematics & Applications",
    "Industries & Careers",
    "Future Scope"
])


with tab1:
    st.header("Understanding the Engineering Field")
    st.subheader("Core Engineering Theory")
    st.write(data["theory"])

    st.subheader("What makes this field important?")
    for item in data["applications"]:
        st.write("• " + item)


with tab2:
    st.header("Academic and Technical Foundations")

    left, right = st.columns(2)

    with left:
        st.subheader("Main Engineering Subjects")
        for subject in data["subjects"]:
            st.markdown(
                f"<div class='info-card'>{subject}</div>",
                unsafe_allow_html=True
            )

    with right:
        st.subheader("Technical Knowledge")
        for skill in data["technical"]:
            st.markdown(
                f"<div class='info-card'>{skill}</div>",
                unsafe_allow_html=True
            )


with tab3:
    st.header("Mathematics in Engineering")
    st.write(data["mathematics"])

    st.subheader("Real-World Applications")
    for application in data["applications"]:
        st.write("• " + application)


with tab4:
    st.header("Industries and Professional Opportunities")

    left, right = st.columns(2)

    with left:
        st.subheader("Industries")
        for industry in data["industries"]:
            st.write("• " + industry)

    with right:
        st.subheader("Specializations")
        for specialization in data["specializations"]:
            st.write("• " + specialization)

    st.divider()

    st.subheader("Career Roles")

    st.write(
        "These are examples of professional roles associated "
        "with this field. Some roles are interdisciplinary and "
        "may be accessible from other engineering backgrounds."
    )

    role_columns = st.columns(2)

    for index, role in enumerate(data["roles"]):
        with role_columns[index % 2]:
            st.markdown(
                f"<div class='info-card'><h4>{role}</h4></div>",
                unsafe_allow_html=True
            )


with tab5:
    st.header("Future Scope and Emerging Opportunities")
    st.write(data["future"])

    st.subheader("Explore More")

    st.write(
        "Engineering fields increasingly overlap. For example, "
        "electronics connects with computing, mechanical systems "
        "connect with robotics, and civil engineering connects "
        "with environmental technology."
    )

st.info(
        "A branch does not restrict you to only the roles listed "
        "under it. Skills, projects, additional learning and "
        "relevant qualifications can open interdisciplinary pathways."
    )


st.divider()

st.caption(
    "CareerPath AI | Engineering Knowledge and Career Exploration"
)