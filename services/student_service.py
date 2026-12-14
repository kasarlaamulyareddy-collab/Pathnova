from utils.database import (
    add_student,
    get_students,
    get_student_count as database_student_count
)


# ---------------- STUDENT REGISTRATION ----------------

def register_student(data):

    required = ["name", "email"]

    for field in required:
        if not data.get(field):
            return False, f"{field.title()} is required."

    try:
        cgpa = float(data.get("cgpa") or 0)

        if not 0 <= cgpa <= 10:
            return False, "CGPA must be between 0 and 10."

    except (ValueError, TypeError):
        return False, "Enter a valid CGPA."

    success = add_student(
        name=data["name"].strip(),
        email=data["email"].strip().lower(),
        phone=data.get("phone", ""),
        branch=data.get("branch", ""),
        year=data.get("year", ""),
        cgpa=cgpa,
        skills=data.get("skills", ""),
        interests=data.get("interests", "")
    )

    if success:
        return True, "Student registered successfully."

    return False, "This email is already registered."


# ---------------- STUDENT COUNT ----------------

def get_student_count():
    return database_student_count()


# ---------------- STUDENT LIST ----------------

def list_students():
    return get_students()