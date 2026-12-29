# AI-Driven Resume Personality Analyzer

This responsible beginner-level project analyzes resume language and reports observable text features such as action verbs, skill keywords, sentence length, vocabulary variety and numeric achievements.

## Run
```bash
python -m pip install -r requirements.txt
streamlit run app.py
``

Paste resume text in the app and select **Analyze writing style**.

## Responsible AI limitation
The project deliberately does **not** claim to predict Big Five personality traits. Personality cannot be reliably inferred from a CV, and a simple text model would risk bias and false conclusions. The displayed indicators are descriptive text statistics only and must not be used to screen, rank, select or reject candidates.
