"""Factories for LangChain analysis chains."""
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

from resume_screener.config.settings import Settings
from resume_screener.llm.prompts import RESUME_ANALYSIS_PROMPT


def build_resume_analysis_chain(settings: Settings):
    """Build the resume analysis LCEL chain."""
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is not configured.")

    llm = ChatOpenAI(
        model=settings.chat_model,
        api_key=settings.openai_api_key,
        temperature=0.2,
    )
    return RESUME_ANALYSIS_PROMPT | llm | StrOutputParser()
