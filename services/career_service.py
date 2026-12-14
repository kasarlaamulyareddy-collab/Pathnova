from utils.database import get_connection
from services.ai_service import generate_career_recommendations
from model import predict_career


def get_student_career_profile(student_email):
    if not student_email:
        return None

    conn = get_connection()

    student = conn.execute("""
        SELECT name, email, branch, year, cgpa, skills, interests
        FROM students
        WHERE email = ?
    """, (student_email.strip().lower(),)).fetchone()

    conn.close()

    return dict(student) if student else None


def get_ml_career_prediction(profile):
    skills = (
        str(profile.get("skills", "")) + " " +
        str(profile.get("interests", ""))
    ).lower()

    student_features = {
        "programming": int(
            any(word in skills for word in
                ["python", "java", "c", "programming"])
        ),
        "electronics": int(
            any(word in skills for word in
                ["electronics", "embedded", "vlsi", "iot"])
        ),
        "mathematics": int(
            any(word in skills for word in
                ["mathematics", "maths", "statistics"])
        ),
        "problem_solving": int(
            "problem solving" in skills or
            "problem-solving" in skills
        ),
        "creativity": int(
            any(word in skills for word in
                ["design", "creative", "innovation"])
        )
    }

    return predict_career(student_features)


def generate_student_career_guidance(student_email):
    profile = get_student_career_profile(student_email)

    if not profile:
        return {
            "success": False,
            "message": "Student not found. Register the student first."
        }

    try:
        ml_prediction = get_ml_career_prediction(profile)
    except Exception as error:
        ml_prediction = f"ML prediction unavailable: {error}"

    ai_recommendations = generate_career_recommendations(
        branch=profile.get("branch", ""),
        skills=profile.get("skills", ""),
        interests=profile.get("interests", ""),
        academic_background=(
            f"Year: {profile.get('year', 'Not specified')}, "
            f"CGPA: {profile.get('cgpa', 0)}"
        )
    )

    return {
        "success": True,
        "student": profile,
        "ml_prediction": ml_prediction,
        "ai_recommendations": ai_recommendations
    }


def get_all_career_profiles():
    conn = get_connection()

    students = conn.execute("""
        SELECT name, email, branch, year, cgpa, skills, interests
        FROM students
        ORDER BY name
    """).fetchall()

    conn.close()

    return [dict(student) for student in students]