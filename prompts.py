def generate_prompt(resume_text, job_description):

    prompt = f"""
    You are an expert ATS Resume Analyzer.

    Compare the following resume with the job description.

    Give:
    1. ATS Match Score
    2. Missing Skills
    3. Resume Strengths
    4. Weaknesses
    5. Improvement Suggestions
    6. ATS Optimization Tips

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    return prompt