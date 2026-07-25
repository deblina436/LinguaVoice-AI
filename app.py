"""Streamlit entry point for LinguaVoice AI."""

import streamlit as st

from linguavoice.ui import configure_page, run_app


def main() -> None:
    """Configure and run the Streamlit application."""
    configure_page()
    st.session_state.setdefault("translated_text", "")
    st.session_state.setdefault("audio_bytes", None)
    run_app()


if __name__ == "__main__":
    main()
