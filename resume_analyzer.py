import os
import re
from PyPDF2 import PdfReader
from docx import Document

# ---------------- Skill Database ----------------

SKILLS_DATABASE = [
    "Python", "Java", "C", "C++", "SQL",
    "HTML", "CSS", "JavaScript",
    "Flask", "Django", "React", "Node.js",
    "Machine Learning", "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Git", "GitHub",
    "Docker", "AWS",
    "Linux", "MongoDB"
]


# ---------------- Extract Text ----------------

def extract_text(file_path):

    text = ""

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":

        reader = PdfReader(file_path)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif extension == ".docx":

        doc = Document(file_path)

        for para in doc.paragraphs:
            text += para.text + "\n"

    return text


# ---------------- Resume Analyzer ----------------

def analyze_resume(file_path):

    text = extract_text(file_path)

    lower_text = text.lower()

    found_skills = []

    missing_skills = []

    score = 0

    suggestions = []

    # ---------------- Skills ----------------

    for skill in SKILLS_DATABASE:

        if skill.lower() in lower_text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    score += min(len(found_skills) * 3, 30)

    # ---------------- Email ----------------

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        score += 10
    else:
        suggestions.append("Add a professional email address.")

    # ---------------- Phone ----------------

    if re.search(r"\+?\d[\d\s-]{8,}", text):
        score += 10
    else:
        suggestions.append("Add your phone number.")

    # ---------------- Education ----------------

    education_keywords = [
        "b.tech",
        "btech",
        "bachelor",
        "degree",
        "university",
        "college"
    ]

    if any(word in lower_text for word in education_keywords):
        score += 10
    else:
        suggestions.append("Add your education details.")

    # ---------------- Projects ----------------

    if "project" in lower_text:
        score += 10
    else:
        suggestions.append("Include academic or personal projects.")

    # ---------------- Experience ----------------

    experience_keywords = [
        "experience",
        "intern",
        "internship",
        "worked"
    ]

    if any(word in lower_text for word in experience_keywords):
        score += 10
    else:
        suggestions.append("Add internship or work experience if available.")

    # ---------------- Certifications ----------------

    certification_keywords = [
        "certificate",
        "certification",
        "certified"
    ]

    if any(word in lower_text for word in certification_keywords):
        score += 10
    else:
        suggestions.append("Mention certifications.")

    # ---------------- Git ----------------

    if "github" in lower_text or "git" in lower_text:
        score += 10
    else:
        suggestions.append("Include your GitHub profile.")

    # ---------------- Jobs ----------------

    if "machine learning" in lower_text:

        jobs = [
            "Machine Learning Engineer",
            "AI Engineer",
            "Data Scientist"
        ]

    elif "flask" in lower_text:

        jobs = [
            "Python Developer",
            "Backend Developer",
            "Software Engineer"
        ]

    elif "java" in lower_text:

        jobs = [
            "Java Developer",
            "Software Engineer"
        ]

    else:

        jobs = [
            "Software Engineer",
            "Python Developer",
            "Web Developer"
        ]

    if score > 100:
        score = 100

    return {

        "score": score,

        "skills": found_skills,

        "missing_skills": missing_skills[:10],

        "jobs": jobs,

        "suggestions": suggestions

    }