# AI-Powered Resume Analyzer and Job Recommendation System

A Flask web application that reads a PDF resume, finds technical skills, recommends job roles and shows missing skills.

## Features

- PDF resume upload with validation (type, size, pages, password, empty text)
- Rejects documents that do not look like a resume
- Extracts skills, education and experience, including bordered tables
- Compares the resume with sample job descriptions using TF-IDF and cosine similarity
- Recommends up to 3 job roles and lists missing skills for each

## Technologies

Python, Flask, PyMuPDF, Pandas, NumPy, Scikit-learn, HTML, CSS, JavaScript and Bootstrap.

## How to run (Windows)

1. Open the project folder in VS Code and open a terminal.
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `.\venv\Scripts\activate`
4. Install the libraries: `python -m pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open http://127.0.0.1:5000

An internet connection is needed to load Bootstrap and the fonts.

## Project structure

```
app.py                       Flask routes and error messages
requirements.txt             Required libraries
make_test_files.py           Creates PDFs for error testing
data/job_roles.csv           Sample job dataset
modules/pdf_reader.py        Reads text and tables from PDFs
modules/resume_validator.py  Checks that the PDF looks like a resume
modules/skill_extractor.py   Finds skills
modules/info_extractor.py    Finds education and experience
modules/matcher.py           Job matching and skill gaps
templates/                   HTML pages
static/                      CSS and JavaScript
```

## How it works

1. The PDF is checked and its text is extracted.
2. The app checks for at least two typical resume sections.
3. Skills and sections are found using rules.
4. TF-IDF turns the resume and job descriptions into numbers.
5. Cosine similarity compares them and the best matches are shown.
6. Each role's required skills are compared with the skills found.

## Understanding the score

The score (0 to 100) shows how similar the wording of the resume is to a sample job description. It is **not** a measure of job suitability or the chance of being hired.

## Privacy

The app does not save resumes or use a database. Flask may hold a larger upload in a temporary file while processing it.

## Limitations

- The dataset has only 8 sample roles, not real job postings.
- Only skills in the fixed list are detected.
- Scanned PDFs are not supported.
- Tables without borders and unusual layouts may be read incorrectly.
- The resume check can make mistakes.
- `debug=True` is for development only. Turn it off before putting the app online.