
from backend.resume_parser import extract_text_from_pdf
from backend.jd_parser import extract_text_from_jd
from backend.analyzer import analyze_resume_with_jd


def analyze_documents(resume_path: str, jd_path: str) -> dict:
    resume_data = extract_text_from_pdf(resume_path)
    jd_data = extract_text_from_jd(jd_path)

    analysis = analyze_resume_with_jd(
        resume_data["text"],
        jd_data["text"]
    )

    return {
        "resume": {
            "pages": resume_data["pages"],
            "characters": resume_data["characters"]
        },
        "job_description": {
            "pages": jd_data["pages"],
            "characters": jd_data["characters"]
        },
        "analysis": analysis
    }