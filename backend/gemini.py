import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_resume(resume_text, job_description):
    prompt = f"""
You are an ATS Resume Analyzer.

Resume:
{resume_text}

Job Description:
{job_description}

Return the result in this format:

Match Score:
ATS Score:
Matching Skills:
Missing Skills:
Suggestions:
"""

    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

    return response.text