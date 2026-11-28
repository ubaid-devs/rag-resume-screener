"""Streamlit user interface."""
import logging

import streamlit as st
from dotenv import load_dotenv

from resume_screener.config.settings import get_settings
from resume_screener.services.resume_analyzer import analyze_resume
from resume_screener.services.resume_parser import (
    ResumeParsingError,
    extract_resume_text,
)
from resume_screener.utils.logging_config import configure_logging
from resume_screener.utils.scoring import extract_suitability_score
from resume_screener.vector_store.storage import store_resume_analysis

logger = logging.getLogger(__name__)


@st.cache_resource(show_spinner=False)
def _get_settings():
    return get_settings()


def main() -> None:
    load_dotenv()
    configure_logging()
    st.set_page_config(page_title="RAG Resume Screener", layout="wide")
    st.title("Resume Screening Assistant")
    st.caption(
        "Compare a resume with job requirements and generate an "
        "AI-assisted screening report."
    )

    settings = _get_settings()
    if not settings.openai_api_key:
        st.error(
            "OpenAI API key is missing. Add OPENAI_API_KEY to your local "
            ".env file and restart the application."
        )
        st.stop()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Job requirements")
        job_requirements = st.text_area(
            "Enter the job description or requirements",
            height=300,
            placeholder="Paste the job requirements here...",
        )
    with col2:
        st.subheader("Resume")
        uploaded_file = st.file_uploader(
            "Upload a resume",
            type=["pdf", "docx", "txt"],
            help="Supported formats: PDF, DOCX, and TXT.",
        )

    if st.button("Analyze resume", type="primary"):
        if not job_requirements.strip():
            st.warning("Enter job requirements before starting the analysis.")
            return
        if uploaded_file is None:
            st.warning("Upload a resume before starting the analysis.")
            return

        try:
            with st.spinner("Extracting resume content..."):
                resume_text = extract_resume_text(
                    uploaded_file.name, uploaded_file.getvalue()
                )

            with st.expander("View extracted resume text"):
                st.text(resume_text)

            with st.spinner("Analyzing resume against job requirements..."):
                analysis = analyze_resume(
                    resume_text, job_requirements, settings
                )

            st.subheader("AI-generated analysis")
            st.markdown(analysis)

            score = extract_suitability_score(analysis)
            if score is not None:
                st.metric("Resume suitability score", f"{score}%")
            else:
                st.warning(
                    "Analysis completed, but a valid 0–100% suitability "
                    "score was not found."
                )

            st.download_button(
                "Download analysis",
                data=analysis,
                file_name="resume_analysis.txt",
                mime="text/plain",
            )

            try:
                with st.spinner("Storing analysis in ChromaDB..."):
                    chunks_stored = store_resume_analysis(
                        analysis, uploaded_file.name, settings
                    )
                st.success(
                    f"Analysis stored in the vector database "
                    f"({chunks_stored} chunks)."
                )
            except Exception:
                logger.exception("Could not store analysis in ChromaDB")
                st.warning(
                    "The analysis was generated successfully, but storage "
                    "in the vector database failed. Check your API and "
                    "ChromaDB configuration."
                )

            st.caption(
                "This tool provides decision support only. A qualified "
                "human reviewer must make all hiring decisions."
            )
        except ResumeParsingError as exc:
            st.error(str(exc))
        except Exception:
            logger.exception("Resume screening failed")
            st.error(
                "The screening process failed. Check the application logs "
                "and configuration, then try again."
            )
