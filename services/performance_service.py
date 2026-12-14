from utils.database import get_connection


def add_performance(student_email, subject, marks, semester):
    if not student_email or not subject:
        return False, "Student email and subject are required."

    try:
        marks = float(marks)

        if not 0 <= marks <= 100:
            return False, "Marks must be between 0 and 100."

    except (ValueError, TypeError):
        return False, "Please enter valid marks."

    conn = get_connection()

    student = conn.execute(
        "SELECT id FROM students WHERE email = ?",
        (student_email.strip().lower(),)
    ).fetchone()

    if not student:
        conn.close()
        return False, "Student not found. Register the student first."

    conn.execute("""
        INSERT INTO performance
        (student_email, subject, marks, semester)
        VALUES (?, ?, ?, ?)
    """, (
        student_email.strip().lower(),
        subject.strip(),
        marks,
        semester
    ))

    conn.commit()
    conn.close()

    return True, "Performance record added successfully."


def get_performance(student_email=None):
    conn = get_connection()

    if student_email:
        records = conn.execute("""
            SELECT * FROM performance
            WHERE student_email = ?
            ORDER BY id DESC
        """, (student_email.strip().lower(),)).fetchall()
    else:
        records = conn.execute("""
            SELECT * FROM performance
            ORDER BY id DESC
        """).fetchall()

    conn.close()
    return records


def analyze_performance(student_email):
    records = get_performance(student_email)

    if not records:
        return {
            "status": "No Data",
            "average": 0,
            "total_subjects": 0,
            "strong_subjects": [],
            "weak_subjects": [],
            "recommendations": [
                "Add academic marks to generate your performance analysis."
            ]
        }

    subject_marks = {}

    for record in records:
        subject = record["subject"]
        subject_marks.setdefault(subject, []).append(
            float(record["marks"])
        )

    averages = {
        subject: sum(marks) / len(marks)
        for subject, marks in subject_marks.items()
    }

    overall_average = sum(averages.values()) / len(averages)

    strong = [
        subject for subject, mark in averages.items()
        if mark >= 75
    ]

    weak = [
        subject for subject, mark in averages.items()
        if mark < 50
    ]

    recommendations = []

    if weak:
        recommendations.append(
            "Give additional attention to: " + ", ".join(weak)
        )

    if strong:
        recommendations.append(
            "Continue developing your strengths in: " + ", ".join(strong)
        )

    if not weak and overall_average >= 75:
        recommendations.append(
            "Excellent progress. Maintain your current learning habits."
        )

    if overall_average < 50:
        recommendations.append(
            "Create a structured revision plan and practise regularly."
        )

    if not recommendations:
        recommendations.append(
            "Maintain consistent study habits and monitor your progress."
        )

    return {
        "status": "Analyzed",
        "average": round(overall_average, 2),
        "total_subjects": len(averages),
        "strong_subjects": strong,
        "weak_subjects": weak,
        "subject_averages": averages,
        "recommendations": recommendations
    }


def get_performance_summary():
    records = get_performance()

    if not records:
        return {
            "total_records": 0,
            "average_marks": 0
        }

    marks = [float(record["marks"]) for record in records]

    return {
        "total_records": len(records),
        "average_marks": round(sum(marks) / len(marks), 2)
    }
def remove_performance(performance_id):
    from utils.database import delete_performance

    success = delete_performance(performance_id)

    if success:
        return True, "Performance record deleted successfully."

    return False, "Record not found."