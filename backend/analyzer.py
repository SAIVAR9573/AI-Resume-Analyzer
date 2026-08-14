import json
import fitz
from backend.ai_service import ask_gemini


def analyze_resume_with_jd(resume_text: str, jd_text: str) -> dict:
    prompt = f"""
You are an expert technical recruiter and resume evaluator.

Analyze the candidate's resume against the provided job description.

RESUME:
----------------
{resume_text}
----------------

JOB DESCRIPTION:
----------------
{jd_text}
----------------

Your task:

1. Identify skills clearly demonstrated in the resume that are required by the JD.
2. Identify skills partially demonstrated or weakly supported.
3. Identify important JD skills that are missing from the resume.
4. Calculate a realistic match score from 0 to 100.
5. Explain the main reasons for the score.
6. Give practical recommendations for improving the candidate's fit.
7. Do not assume a skill exists unless there is evidence in the resume.
8. Do not invent experience, projects, certifications, or qualifications.

Return ONLY valid JSON in exactly this structure:

{{
    "match_score": 0,
    "matched_skills": [],
    "partial_skills": [],
    "missing_skills": [],
    "strengths": [],
    "recommendations": [],
    "summary": ""
}}
"""

    response = ask_gemini(prompt)

    try:
        cleaned_response = response.strip()

        if cleaned_response.startswith("```"):
            cleaned_response = cleaned_response.replace("```json", "", 1)
            cleaned_response = cleaned_response.replace("```", "", 1)
            cleaned_response = cleaned_response.strip()

        return json.loads(cleaned_response)

    except json.JSONDecodeError:
        return {
            "error": "Gemini did not return valid JSON.",
            "raw_response": response
        }