"""AI Applicant Tracking System - Streamlit demo with resume/job matching."""
import io
import re
from datetime import date
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Applicant Tracking System", page_icon="🧑‍💼", layout="wide")
st.title("AI-Powered Applicant Tracking System")
st.caption("Demo dashboard for organizing applications and comparing resume text with a job description.")

if "candidates" not in st.session_state:
    st.session_state.candidates = []

def clean_text(text):
    return re.sub(r"\s+", " ", text or "").strip()

def similarity(resume, job):
    if not clean_text(resume) or not clean_text(job):
        return 0.0
    matrix = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
    return round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100), 1)

with st.sidebar:
    st.header("Add candidate")
    name = st.text_input("Candidate name")
    email = st.text_input("Email")
    role = st.text_input("Applied role")
    status = st.selectbox("Application status", ["Applied", "Interview", "Selected", "Rejected"])
    deadline = st.date_input("Next action deadline", value=date.today())
    resume_file = st.file_uploader("Upload resume (.txt)", type=["txt"])
    resume_text = resume_file.getvalue().decode("utf-8", errors="ignore") if resume_file else ""
    manual_resume = st.text_area("Or paste resume text", height=120)
    if st.button("Add candidate", type="primary"):
        text = clean_text(manual_resume or resume_text)
        if name.strip() and text:
            st.session_state.candidates.append({"Name":name.strip(),"Email":email.strip(),"Role":role.strip(),"Status":status,"Deadline":str(deadline),"Resume":text})
            st.success("Candidate added.")
        else:
            st.error("Enter a candidate name and provide resume text.")

st.subheader("Job description")
job_description = st.text_area("Paste the job description to calculate resume similarity", height=150)
rows = []
for candidate in st.session_state.candidates:
    item = candidate.copy()
    item["Similarity (%)"] = similarity(item["Resume"], job_description)
    item["Deadline alert"] = "Overdue" if date.fromisoformat(item["Deadline"]) < date.today() and item["Status"] not in ["Selected", "Rejected"] else "On track"
    rows.append(item)

if rows:
    df = pd.DataFrame(rows)
    a,b,c = st.columns(3)
    a.metric("Total candidates", len(df))
    b.metric("Interviews", int((df["Status"] == "Interview").sum()))
    c.metric("Selected", int((df["Status"] == "Selected").sum()))
    st.subheader("Candidate dashboard")
    st.dataframe(df[["Name","Email","Role","Status","Similarity (%)","Deadline","Deadline alert"]].sort_values("Similarity (%)", ascending=False), use_container_width=True)
    st.subheader("Update application status")
    selected_name = st.selectbox("Candidate", [x["Name"] for x in st.session_state.candidates])
    new_status = st.selectbox("New status", ["Applied", "Interview", "Selected", "Rejected"], key="new_status")
    if st.button("Update status"):
        for candidate in st.session_state.candidates:
            if candidate["Name"] == selected_name:
                candidate["Status"] = new_status
        st.success("Status updated.")
        st.rerun()
    csv = df.drop(columns=["Resume"]).to_csv(index=False).encode("utf-8")
    st.download_button("Download candidate report (CSV)", csv, "candidate_tracking_report.csv", "text/csv")
else:
    st.info("Add a candidate from the sidebar to start the dashboard.")

st.warning("The similarity score is a basic TF-IDF text-overlap measure, not a hiring decision or proof of candidate suitability. Review applications fairly and manually.")
