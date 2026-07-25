"""Integrations for document extraction, translation, and speech synthesis."""

import tempfile
from typing import BinaryIO

import pandas as pd
import PyPDF2
from gtts import gTTS

from linguavoice.config import GEMINI_MODEL, get_gemini_client


def extract_text_from_file(uploaded_file: BinaryIO, filename: str) -> str:
    """Extract text from a supported TXT, PDF, or CSV upload."""
    name = filename.lower()
    uploaded_file.seek(0)

    if name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8")

    if name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        return "".join(page.extract_text() or "" for page in reader.pages)

    if name.endswith(".csv"):
        uploaded_file.seek(0)
        dataframe = pd.read_csv(uploaded_file)
        return dataframe.to_string(index=False)

    raise ValueError("Unsupported file type. Please upload a .txt, .pdf, or .csv file.")


def get_translation(text: str, language: str) -> str:
    """Translate text with Gemini and return only the translated content."""
    prompt = (
        f"Translate the following text into {language}. "
        "Return only the translated text without explanations or quotes.\n\n"
        f"{text}"
    )
    response = get_gemini_client().models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    return response.text.strip()


def synthesize_speech(text: str, language_code: str) -> bytes:
    """Convert translated text to MP3 bytes using gTTS."""
    with tempfile.NamedTemporaryFile(suffix=".mp3") as temporary_file:
        gTTS(text=text, lang=language_code).save(temporary_file.name)
        temporary_file.seek(0)
        return temporary_file.read()
