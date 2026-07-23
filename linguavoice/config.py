"""Application configuration and supported language definitions."""

from dataclasses import dataclass

import streamlit as st
from google import genai

GEMINI_MODEL = "gemini-3.5-flash"


@dataclass(frozen=True)
class Language:
    """Configuration required to translate and synthesize a language."""

    code: str
    flag: str


LANGUAGES: dict[str, Language] = {
    "Spanish": Language(code="es", flag="🇪🇸"),
    "French": Language(code="fr", flag="🇫🇷"),
    "German": Language(code="de", flag="🇩🇪"),
    "Hindi": Language(code="hi", flag="🇮🇳"),
    "Bengali": Language(code="bn", flag="🇧🇩"),
}


@st.cache_resource
def get_gemini_client() -> genai.Client:
    """Create and cache a Gemini client for the application process."""
    genai_key = st.secrets.get("GEMINI_API_KEY")
    if not genai_key:
        raise RuntimeError("GEMINI_API_KEY is not configured in Streamlit secrets.")

    return genai.Client(api_key=genai_key)
