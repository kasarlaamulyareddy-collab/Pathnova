import re
import random


ASSISTANT_NAME = "Pathnova Student Assistant"


def get_ai_response(question, context=None, system_prompt=None):
        question = str(question).strip().lower()

        if not question:
            return "Please enter a question so I can help you."

        # 1. Basic programming concepts
        if "what is python" in question or "meaning of python" in question:
            return (
                "Python is a high-level, general-purpose programming language. "
                "It is known for its readable syntax and is used in web development, "
                "automation, data science, artificial intelligence and machine learning."
            )

        if "what is c language" in question or "what is c programming" in question:
            return (
                "C is a general-purpose procedural programming language. "
                "It is widely used in embedded systems, operating systems and "
                "low-level programming."
            )

        # 2. Engineering branches
        branches = {
            "ece": "Electronics and Communication Engineering",
            "eee": "Electrical and Electronics Engineering",
            "cse": "Computer Science and Engineering",
            "mechanical": "Mechanical Engineering",
            "civil": "Civil Engineering",
            "it": "Information Technology",
            "aiml": "Artificial Intelligence and Machine Learning",
        }

        for key, branch in branches.items():
            if key in question:
                return (
                    f"{branch} focuses on developing technical knowledge and "
                    "practical engineering skills. Its opportunities depend on "
                    "your interests, specializations and skills. You can explore "
                    "its subjects, career paths, projects and job opportunities."
                )

        # 3. Career choices
        if any(word in question for word in [
            "career", "career choice", "career options",
            "which career", "future scope", "job opportunities"
        ]):
            return (
                "Choosing a career depends on your interests, strengths and "
                "long-term goals.\n\n"
                "Some engineering career areas include:\n"
                "- Embedded Systems\n"
                "- VLSI Design\n"
                "- Software Development\n"
                "- Artificial Intelligence and Machine Learning\n"
                "- Robotics and Automation\n"
                "- Core Electronics\n"
                "- Government and Research Careers\n\n"
                "Explore the required skills, courses and job roles before choosing."
            )

        # 4. Engineering specializations
        if any(word in question for word in [
            "specialization", "specialisation", "embedded",
            "vlsi", "robotics", "artificial intelligence",
            "machine learning", "data science"
        ]):
            return (
                "Engineering specializations help you develop expertise in a "
                "particular technical area.\n\n"
                "Popular options include:\n"
                "- Embedded Systems: Hardware and software integration.\n"
                "- VLSI: Design of integrated circuits and chips.\n"
                "- Robotics: Intelligent machines and automation.\n"
                "- AI and ML: Intelligent systems and data-driven applications.\n"
                "- Data Science: Data analysis and predictive modelling.\n\n"
                "Choose based on your interests and the skills you want to develop."
            )

        # 5. Competitive examinations
        if any(word in question for word in [
            "gate", "ese", "engineering services",
            "competitive exam", "government exam"
        ]):
            return (
                "Engineering competitive examinations can open opportunities "
                "in higher education, public-sector organisations and government "
                "technical services.\n\n"
                "GATE is useful for postgraduate admissions and certain PSU "
                "recruitments. ESE is conducted for engineering services.\n\n"
                "Start with your core engineering subjects, mathematics and "
                "general aptitude. Always check the latest official eligibility "
                "and examination notifications."
            )

        # 6. Learning roadmaps
        if any(word in question for word in [
            "roadmap", "how to learn", "learning path",
            "where should i start", "how can i start"
        ]):
            return (
                "A useful technical learning roadmap is:\n\n"
                "1. Understand the fundamentals.\n"
                "2. Learn the important concepts of your chosen subject.\n"
                "3. Practise with small exercises.\n"
                "4. Build practical projects.\n"
                "5. Learn tools used in the industry.\n"
                "6. Create a portfolio of your work.\n"
                "7. Explore internships and advanced learning opportunities.\n\n"
                "Choose a specific subject or specialization to make this roadmap "
                "more detailed."
            )

        # 7. Course information
        if any(word in question for word in [
            "course", "syllabus", "subjects", "curriculum",
            "degree", "btech", "mtech"
        ]):
            return (
                "Engineering courses combine theoretical knowledge, practical "
                "laboratory work and technical applications.\n\n"
                "To explore a course, consider its core subjects, prerequisites, "
                "laboratory components, available specializations and career "
                "opportunities.\n\n"
                "Tell me the course or engineering branch you want to explore."
            )

        # 8. Skills and projects
        if any(word in question for word in [
            "skills", "project", "projects", "internship",
            "resume", "portfolio"
        ]):
            return (
                "Practical skills and projects help you connect classroom "
                "knowledge with real-world applications.\n\n"
                "Start by strengthening your fundamentals, learning relevant "
                "technical tools, completing small projects and documenting "
                "your work. Look for internships that match your interests."
            )

        # 9. General fallback
        return (
            "That's an interesting question. I can help you explore it further "
            "and connect it with your academic learning or future career goals. "
            "Could you share a little more detail?"
        )
def generate_career_recommendations(
        branch, skills, interests, academic_background=""
    ):
        skills_text = str(skills).lower()
        interests_text = str(interests).lower()
        combined = skills_text + " " + interests_text

        careers = []

        if any(x in combined for x in ["python", "programming", "java", "c++"]):
            careers.append("Software Development")

        if any(x in combined for x in ["embedded", "electronics", "iot"]):
            careers.append("Embedded Systems Engineering")

        if any(x in combined for x in ["vlsi", "verilog", "digital"]):
            careers.append("VLSI and Digital Design")

        if any(x in combined for x in ["mathematics", "statistics", "data"]):
            careers.append("Data Analytics")

        if any(x in combined for x in ["design", "robotics", "automation"]):
            careers.append("Robotics and Automation")

        if not careers:
            careers = [
                "Embedded Systems",
                "Software Development",
                "VLSI Design",
                "Communication Systems",
                "Electronics Design"
            ]

        return (
            f"Career exploration for {branch} 🎯\n\n"
            f"Suggested career areas:\n"
            + "\n".join(f"- {career}" for career in careers)
            + "\n\nBuild practical projects, develop relevant skills "
            "and explore each field before choosing a specialization."
        )


def generate_study_plan(subjects, weak_areas, available_hours):
        try:
            hours = max(1, min(12, int(float(available_hours))))
        except (ValueError, TypeError):
            hours = 2

        return (
            "📅 YOUR STUDY PLAN\n\n"
            f"Available study time: {hours} hours per day\n"
            f"Subjects: {subjects}\n"
            f"Priority topics: {weak_areas}\n\n"
            f"Suggested schedule:\n"
            f"- {hours * 0.4:.1f} hours: Priority topics\n"
            f"- {hours * 0.3:.1f} hours: Subject revision\n"
            f"- {hours * 0.2:.1f} hours: Practice questions\n"
            f"- {hours * 0.1:.1f} hours: Quick review\n\n"
            "Review your progress at the end of each week."
        )

def generate_performance_guidance(performance_data):
        return (
            "📊 ACADEMIC IMPROVEMENT GUIDANCE\n\n"
            f"Recorded performance:\n{performance_data}\n\n"
            "Suggested next steps:\n"
            "1. Identify subjects needing more practice.\n"
            "2. Revise fundamental concepts.\n"
            "3. Practise questions regularly.\n"
            "4. Track marks after each assessment.\n"
            "5. Adjust your weekly study plan."
        )
def review_resume_with_ai(resume_text):
            text = str(resume_text).lower()
    
            sections = {
                "Education": ["education"],
                "Skills": ["skills"],
                "Projects": ["projects"],
                "Experience": ["experience", "internship"],
                "Certifications": ["certifications", "certificates"]
            }
    
            found = [
                name for name, words in sections.items()
                if any(word in text for word in words)
            ]
    
            missing = [
                name for name in sections
                if name not in found
            ]
    
            return (
                "RESUME REVIEW\n\n"
                f"Sections found: {', '.join(found) or 'None'}\n"
                f"Missing sections: {', '.join(missing) or 'None'}\n\n"
                "Suggestions:\n"
                "- Improve formatting.\n"
                "- Highlight technical skills.\n"
                "- Add academic projects.\n"
                "- Include relevant certifications.\n"
                "- Check grammar and spelling.\n"
            )
