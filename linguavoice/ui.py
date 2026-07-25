"""Streamlit presentation layer for LinguaVoice AI."""

import streamlit as st

from linguavoice.config import LANGUAGES, Language
from linguavoice.services import (
    extract_text_from_file,
    get_translation,
    synthesize_speech,
)


def configure_page() -> None:
    """Configure Streamlit page metadata and application styling."""
    st.set_page_config(
        page_title="LinguaVoice AI Translator",
        page_icon="🌐",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(
        """
        <style>
        html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
        .hero { background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #2563EB 100%); border-radius: 18px; padding: 2rem 2.25rem; margin-bottom: 1.5rem; color: white; box-shadow: 0 18px 40px rgba(79, 70, 229, 0.25); }
        .hero h1 { margin: 0 0 0.5rem 0; font-size: 2.1rem; font-weight: 700; letter-spacing: -0.02em; }
        .hero p { margin: 0; opacity: 0.92; font-size: 1.02rem; line-height: 1.55; }
        .feature-pill { display: inline-block; background: rgba(255, 255, 255, 0.16); border: 1px solid rgba(255, 255, 255, 0.22); border-radius: 999px; padding: 0.35rem 0.85rem; margin: 0.35rem 0.5rem 0 0; font-size: 0.82rem; font-weight: 500; }
        .panel { background: #1E293B; border: 1px solid #334155; border-radius: 16px; padding: 1.25rem 1.35rem; min-height: 320px; }
        .panel-title { font-size: 0.78rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #94A3B8; margin-bottom: 0.75rem; }
        .result-box { background: #0F172A; border: 1px solid #334155; border-radius: 12px; padding: 1rem 1.1rem; min-height: 180px; line-height: 1.65; color: #E2E8F0; white-space: pre-wrap; }
        .empty-state { color: #64748B; font-style: italic; padding: 2rem 0; text-align: center; }
        .stat-chip { display: inline-flex; align-items: center; gap: 0.35rem; background: #0F172A; border: 1px solid #334155; border-radius: 999px; padding: 0.35rem 0.8rem; font-size: 0.82rem; color: #CBD5E1; margin-right: 0.5rem; }
        div[data-testid="stButton"] > button[kind="primary"] { background: linear-gradient(135deg, #6366F1, #8B5CF6); border: none; border-radius: 12px; font-weight: 600; padding: 0.65rem 1.25rem; box-shadow: 0 10px 24px rgba(99, 102, 241, 0.28); }
        .stTabs [data-baseweb="tab-list"] { gap: 8px; }
        .stTabs [data-baseweb="tab"] { border-radius: 10px 10px 0 0; padding: 10px 18px; font-weight: 600; }
        section[data-testid="stSidebar"] { background: linear-gradient(180deg, #111827 0%, #0F172A 100%); }
        </style>
        """,
        unsafe_allow_html=True,
    )


def count_words(text: str) -> int:
    """Return the number of whitespace-delimited words."""
    return len(text.split()) if text.strip() else 0


def render_health_check() -> None:
    """Render a lightweight health response without calling external APIs."""
    st.status("LinguaVoice AI is up and running", state="complete")
    st.json({
        "status": "healthy",
        "service": "linguavoice-ai",
        "checks": {"streamlit_app": "ok", "application_process": "ok"},
    })


def render_hero() -> None:
    """Render the application header."""
    st.markdown(
        """
        <div class="hero">
            <h1>🌐 LinguaVoice AI Translator</h1>
            <p>Translate text instantly, upload documents, and hear the result with natural speech.</p>
            <div><span class="feature-pill">✨ Gemini AI</span><span class="feature-pill">🔊 Text-to-Speech</span><span class="feature-pill">📄 TXT · PDF · CSV</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> str:
    """Render settings and return the selected target language."""
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        st.caption("Choose your target language and review your input before translating.")
        language = st.selectbox(
            "Target language",
            options=list(LANGUAGES),
            format_func=lambda name: f"{LANGUAGES[name].flag}  {name}",
        )
        st.divider()
        st.markdown("### 🧭 How it works")
        st.markdown("1. **Add your text** — type or upload a file  \n2. **Pick a language** — from the list above  \n3. **Translate & listen** — get audio instantly")
    return language


def render_input_panel() -> str:
    """Render text/file input and return extracted text."""
    st.markdown('<div class="panel-title">Step 1 · Your content</div>', unsafe_allow_html=True)
    tab_type, tab_upload = st.tabs(["✍️ Type text", "📁 Upload file"])
    text_input = ""

    with tab_type:
        text_input = st.text_area("Enter text to translate", height=220, placeholder="Type or paste anything you want translated…", label_visibility="collapsed")
    with tab_upload:
        uploaded_file = st.file_uploader("Upload a document", type=["txt", "pdf", "csv"], help="Supported formats: plain text, PDF, and CSV.")
        if uploaded_file is not None:
            try:
                text_input = extract_text_from_file(uploaded_file, uploaded_file.name)
                st.success(f"Loaded **{uploaded_file.name}** successfully.")
                with st.expander("Preview extracted text", expanded=False):
                    preview = text_input[:1200]
                    st.text(preview + ("…" if len(text_input) > 1200 else ""))
            except Exception as exc:
                st.error(f"Could not read file: {exc}")

    if text_input.strip():
        st.markdown(f'<span class="stat-chip">📝 {len(text_input):,} characters</span><span class="stat-chip">🔤 {count_words(text_input):,} words</span>', unsafe_allow_html=True)
    return text_input


def render_output_panel(text_input: str, target_language: str) -> None:
    """Render translation controls, result, audio player, and download."""
    st.markdown('<div class="panel-title">Step 2 · Translation</div>', unsafe_allow_html=True)
    if st.button("Translate & Generate Speech", type="primary", use_container_width=True):
        if not text_input.strip():
            st.warning("Please enter text or upload a file before translating.")
        else:
            try:
                with st.spinner(f"Translating to {target_language}…"):
                    translated_text = get_translation(text_input.strip(), target_language)
                st.session_state.translated_text = translated_text
                st.session_state.target_lang = target_language
                with st.spinner("Creating audio…"):
                    language: Language = LANGUAGES[target_language]
                    st.session_state.audio_bytes = synthesize_speech(translated_text, language.code)
                st.success("Translation complete!")
            except Exception as exc:
                st.error(f"Something went wrong: {exc}")

    if st.session_state.get("translated_text"):
        language = LANGUAGES[st.session_state.get("target_lang", target_language)]
        st.markdown(f"**{language.flag} {st.session_state.get('target_lang', target_language)}**")
        st.markdown(f'<div class="result-box">{st.session_state.translated_text}</div>', unsafe_allow_html=True)
        if st.session_state.get("audio_bytes"):
            st.audio(st.session_state.audio_bytes, format="audio/mp3")
            st.download_button("⬇️ Download audio", data=st.session_state.audio_bytes, file_name=f"translation_{language.code}.mp3", mime="audio/mpeg", use_container_width=True)
    else:
        st.markdown('<div class="empty-state">Your translation will appear here after you click the button.</div>', unsafe_allow_html=True)


def run_app() -> None:
    """Render the main application experience."""
    query_health = st.query_params.get("health", [""])
    if query_health and query_health[0] == "1":
        render_health_check()
        return

    render_hero()
    target_language = render_sidebar()
    col_input, col_output = st.columns(2, gap="large")
    with col_input:
        text_input = render_input_panel()
    with col_output:
        render_output_panel(text_input, target_language)
