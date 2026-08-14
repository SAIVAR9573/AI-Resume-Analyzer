import fitz


def extract_text_from_pdf(file_path: str) -> dict:
    document = fitz.open(file_path)

    text = ""

    for page in document:
        text += page.get_text()

    page_count = len(document)

    document.close()

    text = text.strip()

    return {
        "text": text,
        "pages": page_count,
        "characters": len(text)
    }