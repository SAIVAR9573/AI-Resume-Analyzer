from fastapi import FastAPI, UploadFile, File, Form
from resume_parser import extract_resume_text
from gemini import analyze_resume
from database import collection
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    # Step 1: Extract text from the resume
    resume_text = extract_resume_text(file.file)

    # Step 2: Analyze with Gemini
    result = analyze_resume(resume_text, job_description)

    # Step 3: Save to MongoDB
    document = {
        "resume_name": file.filename,
        "date": str(datetime.now()),
        "analysis": result
    }

    collection.insert_one(document)

    # Step 4: Return the result to the frontend
    return {
        "analysis": result
    }