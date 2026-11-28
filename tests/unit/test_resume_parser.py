import pytest

from resume_screener.services.resume_parser import (
    ResumeParsingError,
    extract_resume_text,
)


def test_rejects_unsupported_extension():
    with pytest.raises(ResumeParsingError, match="Unsupported file format"):
        extract_resume_text("resume.rtf", b"content")


def test_rejects_empty_file():
    with pytest.raises(ResumeParsingError, match="empty"):
        extract_resume_text("resume.txt", b"")
