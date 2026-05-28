import streamlit as st
import google.generativeai as genai
import os

from dotenv import load_dotenv

from utils.resume_parser import extract_text_from_pdf
from utils.text_cleaner import clean_text
from utils.ats_score import calculate_ats_score
from utils.prompts import generate_prompt

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit UI
st.sidebar.title("About")
st.sidebar.write("AI Resume Analyzer is an AI-powered application that analyzes resumes against job descriptions using NLP and Generative AI. It extracts skills, keywords, and experience from resumes, calculates ATS match scores using similarity analysis, identifies missing skills, and provides AI-generated suggestions for resume improvement and ATS optimization through an interactive Streamlit-based interface.")

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer")

st.write("Upload Resume and Compare with Job Description")

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

# Job Description Input
job_description = st.text_area(
    "Paste Job Description"
)

# Analyze Button
if st.button("Analyze Resume"):

    if uploaded_file and job_description:

        # Extract Resume Text
        resume_text = extract_text_from_pdf(uploaded_file)

        # Clean Text
        cleaned_resume = clean_text(resume_text)
        cleaned_jd = clean_text(job_description)

        # ATS Score
        score = calculate_ats_score(
            cleaned_resume,
            cleaned_jd
        )


        st.subheader("ATS Match Score")


        st.progress(int(score))

        st.write(f"Match Score: {score}%")

        # Generate AI Prompt
        prompt = generate_prompt(
            resume_text,
            job_description
        )

        # Gemini Response
        response = model.generate_content(prompt)

        st.subheader("AI Analysis")

        st.write(response.text)

    else:
        st.warning("Please upload resume and job description.")