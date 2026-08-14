import os
import uuid

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from backend.document_manager import RESUME_DIR, JD_DIR
from backend.resume_parser import extract_text_from_pdf
from backend.jd_parser import extract_text_from_jd
from backend.chat_service import chat_with_resume


load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError(
        "TELEGRAM_BOT_TOKEN is not set in the .env file"
    )


MAX_MESSAGE_LENGTH = 4000


# ---------------------------------------------------------
# USER SESSIONS
# ---------------------------------------------------------

user_sessions = {}


def get_user_session(user_id):

    if user_id not in user_sessions:

        user_sessions[user_id] = {
            "resumes": [],
            "jds": [],
            "active_resume": None,
            "active_jd": None,
            "conversation": []
        }

    return user_sessions[user_id]


# ---------------------------------------------------------
# LONG MESSAGE SUPPORT
# ---------------------------------------------------------

async def send_long_message(
    update: Update,
    text: str
):

    if not text:
        return

    for i in range(
        0,
        len(text),
        MAX_MESSAGE_LENGTH
    ):

        chunk = text[
            i:i + MAX_MESSAGE_LENGTH
        ]

        await update.message.reply_text(
            chunk
        )


# ---------------------------------------------------------
# START
# ---------------------------------------------------------

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    get_user_session(user_id)

    await update.message.reply_text(
        "👋 Welcome to CareerMate AI!\n\n"
        "I am your AI career assistant. 🤖\n\n"

        "📄 Upload one or more resumes.\n"
        "📋 Upload one or more job descriptions.\n\n"

        "Then simply ask me questions naturally.\n\n"

        "Examples:\n"
        "• Analyze my resume\n"
        "• What skills am I missing?\n"
        "• Do I have a good chance?\n"
        "• Why is my match score low?\n"
        "• Which resume is better?\n"
        "• What should I learn first?\n"
        "• Give me interview questions\n"
        "• Improve my resume\n\n"

        "You don't need complicated commands."
    )


# ---------------------------------------------------------
# HELP
# ---------------------------------------------------------

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "🤖 CareerMate AI Help\n\n"

        "Upload your resume PDF and job description PDF.\n\n"

        "Then chat with me naturally.\n\n"

        "Examples:\n\n"
        "\"Analyze my resume\"\n"
        "\"What skills am I missing?\"\n"
        "\"Do I get the job?\"\n"
        "\"Compare my resumes\"\n"
        "\"What should I learn?\"\n"
        "\"Give me interview questions\"\n"
        "\"How can I improve my resume?\""
    )


# ---------------------------------------------------------
# DOCUMENT UPLOAD
# ---------------------------------------------------------

async def handle_document(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    document = update.message.document

    if not document:
        return

    filename = document.file_name or "document.pdf"

    if not filename.lower().endswith(".pdf"):

        await update.message.reply_text(
            "❌ Only PDF files are supported."
        )

        return

    await update.message.reply_text(
        "⏳ Reading your PDF..."
    )

    telegram_file = await document.get_file()

    temporary_id = str(uuid.uuid4())

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    temporary_path = os.path.join(
        "uploads",
        f"{temporary_id}.pdf"
    )

    await telegram_file.download_to_drive(
        temporary_path
    )

    context.user_data["pending_document"] = {
        "filename": filename,
        "path": temporary_path
    }

    await update.message.reply_text(
        f"📄 Received:\n{filename}\n\n"

        "What is this document?\n\n"

        "1️⃣ Resume\n"
        "2️⃣ Job Description\n\n"

        "Reply with 1 or 2."
    )


# ---------------------------------------------------------
# DOCUMENT TYPE
# ---------------------------------------------------------

async def handle_document_type(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    text = update.message.text.strip().lower()

    pending = context.user_data.get(
        "pending_document"
    )

    if not pending:
        return

    session = get_user_session(user_id)

    # -----------------------------------------------------
    # RESUME
    # -----------------------------------------------------

    if text in ["1", "resume", "r"]:

        document_id = str(uuid.uuid4())

        os.makedirs(
            RESUME_DIR,
            exist_ok=True
        )

        final_path = os.path.join(
            RESUME_DIR,
            f"{document_id}.pdf"
        )

        try:

            os.replace(
                pending["path"],
                final_path
            )

            resume_data = extract_text_from_pdf(
                final_path
            )

            resume_text = resume_data["text"]

        except Exception as e:

            if os.path.exists(
                pending["path"]
            ):

                os.remove(
                    pending["path"]
                )

            await update.message.reply_text(
                f"❌ Could not read the resume.\n\n{e}"
            )

            context.user_data.pop(
                "pending_document",
                None
            )

            return

        resume = {
            "id": document_id,
            "filename": pending["filename"],
            "path": final_path,
            "text": resume_text
        }

        session["resumes"].append(
            resume
        )

        session["active_resume"] = resume

        session["conversation"] = []

        context.user_data.pop(
            "pending_document",
            None
        )

        await update.message.reply_text(
            "✅ Resume uploaded successfully!\n\n"
            f"📄 {pending['filename']}\n\n"
            "⭐ This is now your active resume.\n\n"
            "You can upload another resume or start chatting."
        )

        return

    # -----------------------------------------------------
    # JOB DESCRIPTION
    # -----------------------------------------------------

    if text in [
        "2",
        "jd",
        "job",
        "job description",
        "jobdescription"
    ]:

        document_id = str(uuid.uuid4())

        os.makedirs(
            JD_DIR,
            exist_ok=True
        )

        final_path = os.path.join(
            JD_DIR,
            f"{document_id}.pdf"
        )

        try:

            os.replace(
                pending["path"],
                final_path
            )

            jd_data = extract_text_from_jd(
                final_path
            )

            jd_text = jd_data["text"]

        except Exception as e:

            if os.path.exists(
                pending["path"]
            ):

                os.remove(
                    pending["path"]
                )

            await update.message.reply_text(
                f"❌ Could not read the job description.\n\n{e}"
            )

            context.user_data.pop(
                "pending_document",
                None
            )

            return

        jd = {
            "id": document_id,
            "filename": pending["filename"],
            "path": final_path,
            "text": jd_text
        }

        session["jds"].append(
            jd
        )

        session["active_jd"] = jd

        session["conversation"] = []

        context.user_data.pop(
            "pending_document",
            None
        )

        await update.message.reply_text(
            "✅ Job description uploaded successfully!\n\n"
            f"📋 {pending['filename']}\n\n"
            "⭐ This is now your active job description.\n\n"
            "You can upload another JD or start chatting."
        )

        return

    await update.message.reply_text(
        "Please reply with:\n\n"
        "1️⃣ Resume\n"
        "2️⃣ Job Description"
    )


# ---------------------------------------------------------
# CHAT
# ---------------------------------------------------------

async def handle_chat(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    question = update.message.text.strip()

    if not question:
        return

    session = get_user_session(user_id)

    active_resume = session.get(
        "active_resume"
    )

    active_jd = session.get(
        "active_jd"
    )

    if not active_resume:

        await update.message.reply_text(
            "📄 Please upload a resume first.\n\n"
            "Send me your resume as a PDF."
        )

        return

    resume_text = active_resume["text"]

    jd_text = ""

    if active_jd:

        jd_text = active_jd["text"]

    await update.message.reply_text(
        "🤔 Thinking..."
    )

    try:

        answer = chat_with_resume(
            question=question,
            resume_text=resume_text,
            jd_text=jd_text,
            previous_messages=session["conversation"]
        )

    except Exception as e:

        await update.message.reply_text(
            f"❌ Something went wrong:\n\n{e}"
        )

        return

    session["conversation"].append(
        {
            "role": "user",
            "content": question
        }
    )

    session["conversation"].append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    if len(session["conversation"]) > 20:

        session["conversation"] = (
            session["conversation"][-20:]
        )

    await send_long_message(
        update,
        answer
    )


# ---------------------------------------------------------
# LIST RESUMES
# ---------------------------------------------------------

async def resumes_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    session = get_user_session(user_id)

    resumes = session["resumes"]

    if not resumes:

        await update.message.reply_text(
            "📄 No resumes uploaded yet."
        )

        return

    message = "📄 Your Resumes:\n\n"

    for index, resume in enumerate(
        resumes,
        start=1
    ):

        active = ""

        if (
            session["active_resume"]
            and session["active_resume"]["id"]
            == resume["id"]
        ):

            active = " ⭐ ACTIVE"

        message += (
            f"{index}. {resume['filename']}"
            f"{active}\n\n"
        )

    await send_long_message(
        update,
        message
    )


# ---------------------------------------------------------
# LIST JOB DESCRIPTIONS
# ---------------------------------------------------------

async def jds_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    session = get_user_session(user_id)

    jds = session["jds"]

    if not jds:

        await update.message.reply_text(
            "📋 No job descriptions uploaded yet."
        )

        return

    message = "📋 Your Job Descriptions:\n\n"

    for index, jd in enumerate(
        jds,
        start=1
    ):

        active = ""

        if (
            session["active_jd"]
            and session["active_jd"]["id"]
            == jd["id"]
        ):

            active = " ⭐ ACTIVE"

        message += (
            f"{index}. {jd['filename']}"
            f"{active}\n\n"
        )

    await send_long_message(
        update,
        message
    )


# ---------------------------------------------------------
# TEXT ROUTER
# ---------------------------------------------------------

async def handle_text(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    pending = context.user_data.get(
        "pending_document"
    )

    if pending:

        await handle_document_type(
            update,
            context
        )

        return

    await handle_chat(
        update,
        context
    )


# ---------------------------------------------------------
# ERROR HANDLER
# ---------------------------------------------------------

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):

    print(
        "Telegram error:",
        context.error
    )


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------

def main():

    application = (
        Application.builder()
        .token(
            TELEGRAM_BOT_TOKEN
        )
        .build()
    )

    application.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    application.add_handler(
        CommandHandler(
            "help",
            help_command
        )
    )

    application.add_handler(
        CommandHandler(
            "resumes",
            resumes_command
        )
    )

    application.add_handler(
        CommandHandler(
            "jds",
            jds_command
        )
    )

    application.add_handler(
        MessageHandler(
            filters.Document.PDF,
            handle_document
        )
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_text
        )
    )

    application.add_error_handler(
        error_handler
    )

    print(
        "CareerMate AI Telegram Chatbot is running..."
    )

    application.run_polling()


if __name__ == "__main__":
    main()