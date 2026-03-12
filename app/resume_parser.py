from pdfminer.high_level import extract_text


def extract_resume_text(file_path):

    text = extract_text(file_path)

    return text


def extract_skills(text):

    skills = [
        "python", "java", "sql", "kafka",
        "machine learning", "docker",
        "spring boot", "aws", "tensorflow"
    ]

    found_skills = []

    for skill in skills:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills