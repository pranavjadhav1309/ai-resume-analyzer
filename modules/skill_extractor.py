import re

# Category -> skill name -> words that may appear in a resume
SKILLS = {
    "Programming": {
        "Python": ["python"], "Java": ["java"], "C++": ["c++"],
        "JavaScript": ["javascript"], "SQL": ["sql"],
    },
    "Web": {
        "HTML": ["html", "html5"], "CSS": ["css", "css3"],
        "Bootstrap": ["bootstrap"], "Flask": ["flask"],
        "Django": ["django"], "React": ["react", "react.js", "reactjs"],
    },
    "AI and data": {
        "Machine Learning": ["machine learning"],
        "Deep Learning": ["deep learning"],
        "NLP": ["nlp", "natural language processing"],
        "Pandas": ["pandas"], "NumPy": ["numpy"],
        "Scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
        "Data Analysis": ["data analysis", "data analytics"],
        "Power BI": ["power bi", "powerbi"], "Excel": ["excel"],
    },
    "Tools and databases": {
        "Git": ["git", "github"], "MySQL": ["mysql"],
        "SQLite": ["sqlite"], "MongoDB": ["mongodb"],
        "Docker": ["docker"], "AWS": ["aws"],
    },
}


def contains(text, word):
    # The word must not be part of a longer word
    pattern = r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9+#])"
    return re.search(pattern, text) is not None


def find_skills(text):
    clean = " ".join(text.lower().split())
    found = {}
    for category, skills in SKILLS.items():
        names = [name for name, words in skills.items()
                 if any(contains(clean, word) for word in words)]
        if names:
            found[category] = names
    return found