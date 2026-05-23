import email as email_module

from flask import Flask, render_template, request
import os

from analyzer import ats_score
from parser.pdf_parser import extract_text_from_pdf
from parser.docx_parser import extract_text_from_docx
from parser.resume_extractor import extract_email
from parser.resume_extractor import extract_phone
from parser.resume_extractor import extract_skills

from analyzer.jd_analyzer import analyze_job_description
from analyzer.skill_matcher import match_skills
from analyzer.grammar_checker import check_grammar
from analyzer.ats_score import calculate_ats_score

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']
    jd_text = request.form['job_description']

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    if file.filename.endswith('.pdf'):
        text = extract_text_from_pdf(filepath)
    else:
        text = extract_text_from_docx(filepath)

    extracted_email = extract_email(text)
    extracted_phone = extract_phone(text)
    resume_skills = extract_skills(text)

    jd_skills = analyze_job_description(jd_text)

    skill_results = match_skills(resume_skills, jd_skills)

    matched_count = len(skill_results.get('matched', []))
    total_required = len(jd_skills) if jd_skills else 0

    skill_match_percent = 0

    if total_required > 0:
        skill_match_percent = (matched_count / total_required) * 100

    grammar = check_grammar(text)

    grammar_score = max(0, 100 - grammar.get('errors', 0))

    final_ats_score = calculate_ats_score(
        skill_match_percent,
        grammar_score,
        80,
        75,
        90
    )

    if final_ats_score >= 80:
        strength = "Strong"

    elif final_ats_score >= 60:
        strength = "Moderate"

    else:
        strength = "Weak"

    suggestions = []

    if len(skill_results.get('missing', [])) > 0:
        suggestions.append(
            "Add missing technical skills relevant to the job."
        )

    if grammar['errors'] > 5:
        suggestions.append(
            "Resume contains too many grammar mistakes."
        )

    if final_ats_score < 70:
        suggestions.append(
            "Improve resume formatting and keyword optimization."
        )

    return render_template(
        'dashboard.html',

        email=extracted_email,
        phone=extracted_phone,

        ats_score=final_ats_score,

        matched=skill_results['matched'],
        missing=skill_results['missing'],

        grammar=grammar,

        strength=strength,

        suggestions=suggestions
    )


if __name__ == '__main__':
    app.run(debug=True)