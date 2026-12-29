# AI-Powered Applicant Tracking System

A Streamlit dashboard to organize candidates, track application stages, compare resume text with a job description, and monitor deadlines.

## Features
- Add candidate name, email, role, resume text and deadline.
- Track Applied, Interview, Selected and Rejected stages.
- Calculate a TF-IDF cosine similarity score between resume and job description.
- Highlight overdue action deadlines.
- Export a candidate report as CSV.

## Run
```bash
python -m pip install -r requirements.txt
streamlit run app.py
``

Upload a plain-text `.txt` resume or paste resume content. PDF/DOCX parsing is intentionally not included in this beginner version.

## Important limitation
The matching score measures text similarity only. It can miss context and must not be used as the sole basis for hiring, rejection, or ranking. Review candidates consistently and manually.
