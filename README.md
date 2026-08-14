# AI Resume Analyzer

AI Resume Analyzer is an AI-powered application that analyzes resumes against job descriptions and provides personalized career insights.

## Features

* 📄 Upload multiple resumes and job descriptions
* 🤖 AI-powered resume analysis
* 📊 Resume-JD match score
* ✅ Matched, partial, and missing skills
* 💡 Resume improvement recommendations
* 💬 AI chatbot for resume and job-related questions
* 📱 Telegram chatbot support

## Tech Stack

* Python
* FastAPI
* Google Gemini API
* PyMuPDF
* python-telegram-bot

## Project Structure

```text
AI-Resume-Analyzer/
├── backend/
├── data/
│   ├── resumes/
│   └── job_descriptions/
├── .gitignore
├── requirements.txt
└── README.md
```

## How It Works

1. Upload a resume and job description.
2. Extract text from the documents.
3. AI compares the resume with the job requirements.
4. Get a match score, skill gaps, strengths, and recommendations.
5. Ask questions through the AI chatbot.

## Run Locally

```bash
venv\Scripts\activate
python -m uvicorn backend.main:app --reload
```

To run the Telegram bot:

```bash
python -m backend.telegram_bot
```

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

Never upload `.env` or personal resumes/job descriptions to GitHub.

## Author

Saivarshith
