import os
import uuid
import shutil


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RESUME_DIR = os.path.join(
    BASE_DIR,
    "data",
    "resumes"
)

JD_DIR = os.path.join(
    BASE_DIR,
    "data",
    "job_descriptions"
)


os.makedirs(RESUME_DIR, exist_ok=True)
os.makedirs(JD_DIR, exist_ok=True)


def save_resume(file_path: str, original_filename: str) -> dict:
    document_id = str(uuid.uuid4())

    extension = os.path.splitext(original_filename)[1].lower()

    saved_filename = f"{document_id}{extension}"

    destination = os.path.join(
        RESUME_DIR,
        saved_filename
    )

    shutil.copy2(file_path, destination)

    return {
        "id": document_id,
        "type": "resume",
        "filename": original_filename,
        "path": destination
    }


def save_job_description(
    file_path: str,
    original_filename: str
) -> dict:

    document_id = str(uuid.uuid4())

    extension = os.path.splitext(original_filename)[1].lower()

    saved_filename = f"{document_id}{extension}"

    destination = os.path.join(
        JD_DIR,
        saved_filename
    )

    shutil.copy2(file_path, destination)

    return {
        "id": document_id,
        "type": "job_description",
        "filename": original_filename,
        "path": destination
    }


def list_resumes() -> list:
    documents = []

    if not os.path.exists(RESUME_DIR):
        return documents

    for filename in os.listdir(RESUME_DIR):

        file_path = os.path.join(
            RESUME_DIR,
            filename
        )

        if os.path.isfile(file_path):

            documents.append({
                "id": os.path.splitext(filename)[0],
                "type": "resume",
                "filename": filename,
                "path": file_path
            })

    return documents


def list_job_descriptions() -> list:
    documents = []

    if not os.path.exists(JD_DIR):
        return documents

    for filename in os.listdir(JD_DIR):

        file_path = os.path.join(
            JD_DIR,
            filename
        )

        if os.path.isfile(file_path):

            documents.append({
                "id": os.path.splitext(filename)[0],
                "type": "job_description",
                "filename": filename,
                "path": file_path
            })

    return documents


def get_resume(document_id: str):
    resumes = list_resumes()

    for resume in resumes:

        if resume["id"] == document_id:
            return resume

    return None


def get_job_description(document_id: str):
    job_descriptions = list_job_descriptions()

    for jd in job_descriptions:

        if jd["id"] == document_id:
            return jd

    return None