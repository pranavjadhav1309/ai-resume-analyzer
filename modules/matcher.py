from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.skill_extractor import find_skills

JOBS_FILE = Path(__file__).resolve().parent.parent / "data" / "job_roles.csv"


def match_jobs(resume_text, top_n=3):
    jobs = pd.read_csv(JOBS_FILE)

    # Turn the job descriptions and the resume into TF-IDF numbers
    documents = jobs["description"].tolist() + [resume_text]
    vectors = TfidfVectorizer(stop_words="english").fit_transform(documents)

    # Compare the resume (last item) with every job
    scores = cosine_similarity(vectors[-1], vectors[:-1])[0]
    jobs["score"] = (scores * 100).round(1)

    best = jobs[jobs["score"] > 0].sort_values("score", ascending=False)
    results = best.head(top_n).to_dict("records")

    # Skill gap: which required skills are not in the resume?
    found = find_skills(resume_text)
    have = {name for names in found.values() for name in names}
    for job in results:
        required = job["skills"].split(";")
        job["missing"] = [skill for skill in required if skill not in have]

    return results