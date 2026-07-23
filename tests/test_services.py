"""Unit tests for local application services."""

from io import BytesIO

import pytest

from linguavoice.config import LANGUAGES
from linguavoice.services import extract_text_from_file


def test_supported_languages_have_speech_codes() -> None:
    assert all(language.code for language in LANGUAGES.values())


def test_extract_text_from_txt() -> None:
    uploaded_file = BytesIO("Hello, world!".encode("utf-8"))
    assert extract_text_from_file(uploaded_file, "message.txt") == "Hello, world!"


def test_reject_unsupported_file_type() -> None:
    with pytest.raises(ValueError, match="Unsupported file type"):
        extract_text_from_file(BytesIO(b"data"), "image.png")
