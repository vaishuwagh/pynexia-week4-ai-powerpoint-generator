# Pynexia Week 4 - Project Index

This repository contains four beginner-friendly Week 4 project implementations.

## 1. Personal Voice Assistant
Folder: [personal_voice_assistant](personal_voice_assistant/)
- Speech input with a typed fallback.
- Text-to-speech responses.
- Time/date, Wikipedia, weather search, web search and website commands.

## 2. AI-Powered Applicant Tracking System
Folder: [ai_applicant_tracking_system](ai_applicant_tracking_system/)
- Streamlit candidate dashboard.
- Application status tracking.
- TF-IDF resume/job-description similarity.
- Deadline alerts and CSV export.

## 3. AI-Based Auto PowerPoint Generator
Files: [main.py](main.py), [requirements.txt](requirements.txt)
- Generates a formatted multi-slide PowerPoint from a topic.
- Includes introduction, key concepts, applications, advantages/challenges and conclusion.
- Saves an editable .pptx file.

Run:
```bash
python -m pip install -r requirements.txt
python main.py --topic "Artificial Intelligence" --output output/ai_presentation.pptx
```

## 4. AI-Driven Resume Personality Analyzer
Folder: [ai_driven_resume_personality_analyzer](ai_driven_resume_personality_analyzer/)
- Reports observable resume text indicators such as action verbs, skill terms and sentence length.
- Does not infer psychological personality or make hiring recommendations.

## General note
These are educational demonstrations. Install each project's requirements in a Python environment before running it. See the README inside each folder for details.
