from flask import Flask, request, jsonify, render_template
import pdfplumber
import json
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
    
app.config["UPLOAD_FOLDER"] = "uploads"

# Load job roles
with open("jobs.json") as f:
    job_roles = json.load(f)

def extract_text_from_pdf(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def match_skills(resume_text, role):
    required_skills = job_roles.get(role, [])
    resume_text = resume_text.lower()

    matched = []
    missing = []

    for skill in required_skills:
        if skill.lower() in resume_text:
            matched.append(skill)
        else:
            missing.append(skill)

    score = 0
    if required_skills:
        score = int((len(matched) / len(required_skills)) * 100)

    return score, matched, missing

@app.route("/analyze", methods=["POST"])
def analyze():

    role = request.form.get("role")
    file = request.files.get("resume")

    if not role or not file:
        return jsonify({"error": "Missing role or resume"}), 400

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    resume_text = extract_text_from_pdf(filepath)

    score, matched, missing = match_skills(resume_text, role)

    return jsonify({
        "score": score,
        "matched": matched,
        "missing": missing
    })

if __name__ == "__main__":
    app.run(debug=True)