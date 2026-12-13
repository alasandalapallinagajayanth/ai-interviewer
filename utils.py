import os

from dotenv import load_dotenv
from pypdf import PdfReader
import streamlit as st


load_dotenv()


# Find one API key in the environment or in Streamlit secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value

    try:
        value = st.secrets[name]
    except Exception:
        value = None

    if not value:
        raise Exception(
            f"A required API key is missing. Open your .env file, add {name}, and restart the app."
        )
    return value


# Read one uploaded PDF directly from memory and limit the result.
def read_resume(uploaded_file):
    try:
        if not uploaded_file.name.lower().endswith(".pdf"):
            raise Exception(
                "That file is not a PDF. Please upload your resume as a .pdf file."
            )

        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception(
                "I couldn't open this PDF. It may be damaged or password-protected. "
                "Please try another file."
            )

        page_text = []
        for page in reader.pages:
            page_text.append(page.extract_text() or "")
        text = "\n\n".join(page_text).strip()

        if len(text) < 100:
            raise Exception(
                "I couldn't find any text in this PDF. It may be a scanned picture. "
                "Please upload a PDF where you can select and copy the text."
            )
        return text[:6000]
    except Exception as error:
        message = str(error)
        friendly_messages = (
            "That file is not a PDF.",
            "I couldn't open this PDF.",
            "I couldn't find any text in this PDF.",
        )
        if any(message.startswith(item) for item in friendly_messages):
            raise
        raise Exception(
            "I couldn't open this PDF. It may be damaged or password-protected. "
            "Please try another file."
        ) from error


# Remove line breaks and repeated spaces, then limit a piece of text.
def clean_one_line(text, max_length):
    if text is None:
        return ""
    clean = " ".join(str(text).replace("\r", " ").replace("\n", " ").split())
    return clean[:max_length]
