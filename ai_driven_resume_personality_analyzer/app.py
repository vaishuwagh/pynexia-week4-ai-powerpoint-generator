"""Resume language and writing-style analyzer (not a psychological assessment)."""
import re
from collections import Counter
import streamlit as st

st.set_page_config(page_title="Resume Language Analyzer", page_icon="📄")
st.title("AI-Driven Resume Personality Analyzer")
st.warning("Responsible-use note: a resume cannot reliably reveal a person's Big Five personality. This demo reports observable writing-style indicators only. It does not predict personality or suitability and must not be used for hiring decisions.")

ACTION_WORDS = ["built","created","designed","developed","managed","led","improved","analyzed","implemented","organized","tested","delivered","collaborated","supported"]
SKILL_WORDS = ["python","java","sql","communication","leadership","teamwork","analysis","research","testing","project","customer","design"]

def analyze(text):
    words = re.findall(r"[a-zA-Z][a-zA-Z'-]*", text.lower())
    counts = Counter(words)
    total = max(len(words), 1)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    action_hits = {w: counts[w] for w in ACTION_WORDS if counts[w]}
    skill_hits = {w: counts[w] for w in SKILL_WORDS if counts[w]}
    numbers = re.findall(r"\b\d+(?:\.\d+)?%?\b", text)
    first_person = counts["i"] + counts["my"] + counts["me"]
    return {
        "Word count": len(words),
        "Sentence count": len(sentences),
        "Average words per sentence": round(len(words) / max(len(sentences),1), 1),
        "Action verb count": sum(action_hits.values()),
        "Action verbs": action_hits,
        "Skill keywords": skill_hits,
        "Number/metric count": len(numbers),
        "First-person references": first_person,
        "Vocabulary variety": round(len(set(words)) / total, 2)
    }

resume = st.text_area("Paste resume text here", height=260, placeholder="Paste the candidate's resume text...")
if st.button("Analyze writing style", type="primary"):
    if not resume.strip():
        st.error("Please paste resume text first.")
    else:
        result = analyze(resume)
        st.subheader("Observable writing indicators")
        cols = st.columns(4)
        for col, key in zip(cols, ["Word count","Sentence count","Action verb count","Number/metric count"]):
            col.metric(key, result[key])
        st.write("**Average sentence length:**", result["Average words per sentence"], "words")
        st.write("**Vocabulary variety (unique words / total words):**", result["Vocabulary variety"])
        st.write("**Action verbs found:**", result["Action verbs"] or "None found")
        st.write("**Skill keywords found:**", result["Skill keywords"] or "None found")
        st.info("These counts describe the text, not the candidate's personality. Writing style is affected by language, editing help, role, culture and experience.")
