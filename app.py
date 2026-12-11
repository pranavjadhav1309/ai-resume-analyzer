from flask import Flask, render_template, request

from modules.info_extractor import extract_section
from modules.matcher import match_jobs
from modules.pdf_reader import PDFError, extract_text
from modules.resume_validator import looks_like_resume
from modules.skill_extractor import find_skills

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB limit


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("resume")

    if file is None or file.filename == "":
        return show_error("Please choose a file.")
    if not file.filename.lower().endswith(".pdf"):
        return show_error("Only PDF files are allowed.")

    try:
        text = extract_text(file.read())
    except PDFError as error:
        return show_error(str(error))

    if not looks_like_resume(text):
        return show_error("This does not look like a resume. Please upload "
                          "a resume with headings such as Education and Skills.")

    return render_template(
        "result.html",
        skills=find_skills(text),
        jobs=match_jobs(text),
        education=extract_section(text, "education"),
        experience=extract_section(text, "experience"),
    )


def show_error(message):
    return render_template("index.html", error=message), 400


@app.errorhandler(413)
def too_large(error):
    return render_template("index.html", error="The file is larger than 5 MB."), 413


if __name__ == "__main__":
    app.run(debug=True)