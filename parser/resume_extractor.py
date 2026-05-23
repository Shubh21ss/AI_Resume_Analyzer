import re

SKILLS_DB = [
    "python",
    "java",
    "flask",
    "django",
    "sql",
    "mysql",
    "mongodb",
    "html",
    "css",
    "javascript",
    "react",
    "nodejs",
    "git",
    "docker",
    "api"
]


def extract_email(text):
    match = re.findall(r'[\w\.-]+@[\w\.-]+', text)
    return match[0] if match else "Not Found"


def extract_phone(text):
    match = re.findall(r'\+?\d[\d -]{8,12}\d', text)
    return match[0] if match else "Not Found"


def extract_skills(text):
    found = []
    text_lower = text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in text_lower:
            found.append(skill)

    return list(set(found))