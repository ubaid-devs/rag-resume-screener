"""Resume text extraction for supported document formats."""
import logging
import os
import tempfile
from pathlib import Path

from langchain_community.document_loaders import (
    Docx2txtLoader,
    PyPDFLoader,
    TextLoader,
)

logger = logging.getLogger(__name__)
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


class ResumeParsingError(Exception):
    """Raised when a resume cannot be parsed."""


def extract_resume_text(file_name: str, file_bytes: bytes) -> str:
    """Extract text from PDF, DOCX, or TXT bytes using a temporary file."""
    suffix = Path(file_name).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise ResumeParsingError(
            f"Unsupported file format: {suffix or 'unknown'}. "
            "Upload a PDF, DOCX, or TXT file."
        )
    if not file_bytes:
        raise ResumeParsingError("The uploaded file is empty.")

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", suffix=suffix, prefix="resume_", delete=False
        ) as temp_file:
            temp_file.write(file_bytes)
            temp_path = temp_file.name

        if suffix == ".pdf":
            loader = PyPDFLoader(temp_path)
        elif suffix == ".docx":
            loader = Docx2txtLoader(temp_path)
        else:
            loader = TextLoader(temp_path, encoding="utf-8")

        documents = loader.load()
        extracted_text = "\n".join(
            document.page_content for document in documents
        ).strip()

        if not extracted_text:
            raise ResumeParsingError(
                "No readable text was found in the uploaded resume."
            )
        return extracted_text
    except ResumeParsingError:
        raise
    except Exception as exc:
        logger.exception("Resume parsing failed for %s", file_name)
        raise ResumeParsingError(
            "Could not read this resume. Check that the file is valid "
            "and contains extractable text."
        ) from exc
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
