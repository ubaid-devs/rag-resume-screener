"""Resume analysis use case."""
import logging

from resume_screener.config.settings import Settings
from resume_screener.llm.chains import build_resume_analysis_chain

logger = logging.getLogger(__name__)


def analyze_resume(
    resume_text: str, job_requirements: str, settings: Settings
) -> str:
    """Analyze resume content against the supplied job requirements."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")
    if not job_requirements.strip():
        raise ValueError("Job requirements cannot be empty.")

    chain = build_resume_analysis_chain(settings)
    logger.info("Starting resume analysis")
    result = chain.invoke(
        {
            "job_requirements": job_requirements.strip(),
            "resume_text": resume_text.strip(),
        }
    )
    if not result or not result.strip():
        raise RuntimeError("The AI model returned an empty analysis.")
    return result
