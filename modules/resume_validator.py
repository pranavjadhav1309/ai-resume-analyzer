import re

# Headings that mean the same thing are grouped together
SECTION_GROUPS = [
    {"education", "academic qualifications", "educational qualification", "academics"},
    {"experience", "work experience", "professional experience", "internship", "internships"},
    {"skills", "technical skills", "key skills"},
    {"projects", "academic projects"},
    {"summary", "profile", "objective", "career objective", "professional summary"},
]


def looks_like_resume(text):
    # Keep only letters and spaces from each line
    lines = {re.sub(r"[^a-z ]", "", line.lower()).strip()
             for line in text.splitlines()}

    # Count how many kinds of section appear as headings
    found = sum(1 for group in SECTION_GROUPS if group & lines)
    return found >= 2