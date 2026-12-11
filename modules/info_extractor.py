import re

SECTIONS = {
    "education": ["education", "academic qualifications",
                  "educational qualification", "academics"],
    "experience": ["experience", "work experience", "internship",
                   "professional experience", "internships"],
}

OTHER_HEADINGS = ["skills", "technical skills", "projects", "certifications",
                  "achievements", "summary", "profile", "objective",
                  "languages", "hobbies", "interests", "declaration"]


def extract_section(text, section):
    all_headings = set(OTHER_HEADINGS)
    for names in SECTIONS.values():
        all_headings.update(names)

    lines = []
    inside = False
    for line in text.splitlines():
        heading = re.sub(r"[^a-z ]", "", line.lower()).strip()
        if heading in all_headings:
            inside = heading in SECTIONS[section]
        elif inside and line.strip():
            lines.append(line.strip())
    return lines[:12]