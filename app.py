"""
AI Translator & Speech Converter
Translate text into multiple languages and listen with text-to-speech.
"""

import tempfile
from pathlib import Path

import google.generativeai as genai
import pandas as pd
import PyPDF2
import streamlit as st
from gtts import gTTS

LANGUAGES = {
    "Spanish": {"code": "es", "flag": "🇪🇸"},
    "French": {"code": "fr", "flag": "🇫🇷"},
    "German": {"code": "de", "flag": "🇩🇪"},
    "Hindi": {"code": "hi", "flag": "🇮🇳"},
    "Bengali": {"code": "bn", "flag": "🇧🇩"}
}

GEMINI_MODEL = "gemini-3.5-flash"

st.set_page_config(
    page_title="LinguaVoice AI Translator",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .hero {
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #2563EB 100%);
        border-radius: 18px;
        padding: 2rem 2.25rem;
        margin-bottom: 1.5rem;
        color: white;
        box-shadow: 0 18px 40px rgba(79, 70, 229, 0.25);
    }

    .hero h1 {
        margin: 0 0 0.5rem 0;
        font-size: 2.1rem;
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    .hero p {
        margin: 0;
        opacity: 0.92;
        font-size: 1.02rem;
        line-height: 1.55;
    }

    .feature-pill {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(255, 255, 255, 0.22);
        border-radius: 999px;
        padding: 0.35rem 0.85rem;
        margin: 0.35rem 0.5rem 0 0;
        font-size: 0.82rem;
        font-weight: 500;
    }

    .panel {
        background: #1E293B;
        border: 1px solid #334155;
        border-radius: 16px;
        padding: 1.25rem 1.35rem;
        min-height: 320px;
    }

    .panel-title {
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #94A3B8;
        margin-bottom: 0.75rem;
    }

    .result-box {
        background: #0F172A;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1rem 1.1rem;
        min-height: 180px;
        line-height: 1.65;
        color: #E2E8F0;
        white-space: pre-wrap;
    }

    .empty-state {
        color: #64748B;
        font-style: italic;
        padding: 2rem 0;
        text-align: center;
    }

    .stat-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        background: #0F172A;
        border: 1px solid #334155;
        border-radius: 999px;
        padding: 0.35rem 0.8rem;
        font-size: 0.82rem;
        color: #CBD5E1;
        margin-right: 0.5rem;
    }

    div[data-testid="stButton"] > button[kind="primary"] {
        background: linear-gradient(135deg, #6366F1, #8B5CF6);
        border: none;
        border-radius: 12px;
        font-weight: 600;
        padding: 0.65rem 1.25rem;
        box-shadow: 0 10px 24px rgba(99, 102, 241, 0.28);
    }

    div[data-testid="stButton"] > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #4F46E5, #7C3AED);
        color: white;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0;
        padding: 10px 18px;
        font-weight: 600;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827 0%, #0F172A 100%);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def configure_gemini() -> None:
    if "gemini_configured" not in st.session_state:
        genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
        st.session_state.gemini_configured = True


def extract_text_from_file(uploaded_file) -> str:
    name = uploaded_file.name.lower()

    if name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8")

    if name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        return "".join(page.extract_text() or "" for page in reader.pages)

    if name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        return df.to_string(index=False)

    raise ValueError("Unsupported file type. Please upload a .txt, .pdf, or .csv file.")


def get_translation(text: str, language: str) -> str:
    model = genai.GenerativeModel(GEMINI_MODEL)
    prompt = (
        f"Translate the following text into {language}. "
        "Return only the translated text without explanations or quotes.\n\n"
        f"{text}"
    )
    response = model.generate_content(prompt)
    return response.text.strip()


def synthesize_speech(text: str, lang_code: str) -> Path:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        audio_path = Path(tmp.name)

    tts = gTTS(text=text, lang=lang_code)
    tts.save(str(audio_path))
    return audio_path


def count_words(text: str) -> int:
    return len(text.split()) if text.strip() else 0


def render_hero() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>🌐 LinguaVoice AI Translator</h1>
            <p>Translate text instantly, upload documents, and hear the result with natural speech.</p>
            <div>
                <span class="feature-pill">✨ Gemini AI</span>
                <span class="feature-pill">🔊 Text-to-Speech</span>
                <span class="feature-pill">📄 TXT · PDF · CSV</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        st.caption("Choose your target language and review your input before translating.")

        language = st.selectbox(
            "Target language",
            options=list(LANGUAGES.keys()),
            format_func=lambda lang: f"{LANGUAGES[lang]['flag']}  {lang}",
        )

        st.divider()

        st.markdown("### 🧭 How it works")
        st.markdown(
            """
            1. **Add your text** — type or upload a file  
            2. **Pick a language** — from the list above  
            3. **Translate & listen** — get audio instantly
            """
        )

        st.divider()
        # st.caption("Powered by Google Gemini and gTTS.")

    return language


def main() -> None:
    configure_gemini()
    render_hero()
    target_lang = render_sidebar()

    col_input, col_output = st.columns(2, gap="large")

    with col_input:
        st.markdown('<div class="panel-title">Step 1 · Your content</div>', unsafe_allow_html=True)

        tab_type, tab_upload = st.tabs(["✍️ Type text", "📁 Upload file"])

        text_input = ""

        with tab_type:
            text_input = st.text_area(
                "Enter text to translate",
                height=220,
                placeholder="Type or paste anything you want translated…",
                label_visibility="collapsed",
            )

        with tab_upload:
            uploaded_file = st.file_uploader(
                "Upload a document",
                type=["txt", "pdf", "csv"],
                help="Supported formats: plain text, PDF, and CSV.",
            )
            if uploaded_file is not None:
                try:
                    text_input = extract_text_from_file(uploaded_file)
                    st.success(f"Loaded **{uploaded_file.name}** successfully.")
                    with st.expander("Preview extracted text", expanded=False):
                        preview = text_input[:1200]
                        st.text(preview + ("…" if len(text_input) > 1200 else ""))
                except Exception as exc:
                    st.error(f"Could not read file: {exc}")

        if text_input.strip():
            st.markdown(
                f"""
                <span class="stat-chip">📝 {len(text_input):,} characters</span>
                <span class="stat-chip">🔤 {count_words(text_input):,} words</span>
                """,
                unsafe_allow_html=True,
            )

    with col_output:
        st.markdown('<div class="panel-title">Step 2 · Translation</div>', unsafe_allow_html=True)

        translate = st.button("Translate & Generate Speech", type="primary", use_container_width=True)

        if translate:
            if not text_input.strip():
                st.warning("Please enter text or upload a file before translating.")
            else:
                try:
                    with st.spinner(f"Translating to {target_lang}…"):
                        translated_text = get_translation(text_input.strip(), target_lang)

                    st.session_state.translated_text = translated_text
                    st.session_state.target_lang = target_lang

                    with st.spinner("Creating audio…"):
                        lang_code = LANGUAGES[target_lang]["code"]
                        audio_path = synthesize_speech(translated_text, lang_code)
                        st.session_state.audio_path = str(audio_path)
                        st.session_state.audio_bytes = audio_path.read_bytes()

                    st.success("Translation complete!")
                except Exception as exc:
                    st.error(f"Something went wrong: {exc}")

        if st.session_state.get("translated_text"):
            flag = LANGUAGES[st.session_state.get("target_lang", target_lang)]["flag"]
            st.markdown(f"**{flag} {st.session_state.get('target_lang', target_lang)}**")
            st.markdown(
                f'<div class="result-box">{st.session_state.translated_text}</div>',
                unsafe_allow_html=True,
            )

            if st.session_state.get("audio_bytes"):
                st.audio(st.session_state.audio_bytes, format="audio/mp3")
                st.download_button(
                    label="⬇️ Download audio",
                    data=st.session_state.audio_bytes,
                    file_name=f"translation_{LANGUAGES[target_lang]['code']}.mp3",
                    mime="audio/mpeg",
                    use_container_width=True,
                )
        else:
            st.markdown(
                '<div class="empty-state">Your translation will appear here after you click the button.</div>',
                unsafe_allow_html=True,
            )


if __name__ == "__main__":
    if "translated_text" not in st.session_state:
        st.session_state.translated_text = ""
    if "audio_bytes" not in st.session_state:
        st.session_state.audio_bytes = None
    main()
