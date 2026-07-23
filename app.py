"""Streamlit entry point for LinguaVoice AI."""

import streamlit as st

from linguavoice.ui import configure_page, run_app


def main() -> None:
    """Configure and run the Streamlit application."""
    configure_page()
    if "translated_text" not in st.session_state:
        st.session_state.translated_text = ""
    if "audio_bytes" not in st.session_state:
        st.session_state.audio_bytes = None
    run_app()


if __name__ == "__main__":
    main()
