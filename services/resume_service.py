import re
from utils.database import get_connection


SKILL_KEYWORDS = [
    "python", "java", "c", "c++", "sql", "html", "css",
    "javascript", "machine learning", "artificial intelligence",
    "data analysis", "excel", "communication", "leadership",
    "problem solving", "teamwork", "embedded systems",
    "matlab", "verilog", "vlsi", "iot", "arduino",
    "microcontrollers", "digital electronics", "autocad"
]


def extract_resume_text(uploaded_file):
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        try:
            import fitz
            document = fitz.open(
                stream=uploaded_file.getvalue(),
                filetype="pdf"
            )
            return "\n".join(page.get_text() for page in document)

        except Exception as error:
            raise ValueError(f"Unable to read PDF: {error}")

    elif filename.endswith(".txt"):
        return uploaded_file.getvalue().decode(
            "utf-8", errors="ignore"
        )

    raise ValueError("Please upload a PDF or TXT resume.")


def analyze_resume(resume_text):
    if not resume_text or len(resume_text.strip()) < 50:
        return {
            "score": 0,
            "skills": [],
            "sections": [],
            "missing_sections": [
                "Experience", "Education", "Skills", "Projects"
            ],
            "suggestions": [
                "Upload a resume containing sufficient information."
            ]
        }

    text = resume_text.lower()

    sections_to_check = {
        "Education": ["education", "academic"],
        "Experience": ["experience", "internship", "work experience"],
        "Skills": ["skills", "technical skills"],
        "Projects": ["projects", "project"],
        "Certifications": ["certifications", "certificates"]
    }

    found_sections = []
    missing_sections = []

    for section, keywords in sections_to_check.items():
        if any(keyword in text for keyword in keywords):
            found_sections.append(section)
        else:
            missing_sections.append(section)

    detected_skills = [
        skill for skill in SKILL_KEYWORDS
        if re.search(
            r"(?<![a-z0-9+#])" + re.escape(skill) + r"(?![a-z0-9+#])",
            text
        )
    ]

    score = 0

    score += len(found_sections) * 10
    score += min(len(detected_skills) * 5, 25)

    if len(resume_text) >= 500:
        score += 15

    if len(resume_text) >= 1000:
        score += 10

    score = min(score, 100)

    suggestions = []

    if "Education" in missing_sections:
        suggestions.append("Add your educational qualifications.")

    if "Experience" in missing_sections:
        suggestions.append(
            "Include internships, volunteering or relevant experience."
        )

    if "Skills" in missing_sections:
        suggestions.append("Add your technical and professional skills.")

    if "Projects" in missing_sections:
        suggestions.append(
            "Include projects with technologies and your contributions."
        )

    if "Certifications" in missing_sections:
        suggestions.append("Include relevant certifications if available.")

    if not detected_skills:
        suggestions.append(
            "Mention relevant skills clearly in your resume."
        )

    if not suggestions:
        suggestions.append(
            "Your resume contains the main sections. Keep improving "
            "it with measurable achievements."
        )

    return {
        "score": score,
        "skills": detected_skills,
        "sections": found_sections,
        "missing_sections": missing_sections,
        "suggestions": suggestions
    }


def save_resume_analysis(student_email, filename, analysis):
    conn = get_connection()

    student = conn.execute(
        "SELECT id FROM students WHERE email = ?",
        (student_email.strip().lower(),)
    ).fetchone()

    if not student:
        conn.close()
        return False

    import json

    conn.execute("""
        INSERT INTO resumes
        (student_email, filename, analysis, score)
        VALUES (?, ?, ?, ?)
    """, (
        student_email.strip().lower(),
        filename,
        json.dumps(analysis),
        analysis["score"]
    ))

    conn.commit()
    conn.close()

    return True


def get_resume_history(student_email):
    conn = get_connection()

    records = conn.execute("""
        SELECT * FROM resumes
        WHERE student_email = ?
        ORDER BY id DESC
    """, (student_email.strip().lower(),)).fetchall()

    conn.close()
    return records