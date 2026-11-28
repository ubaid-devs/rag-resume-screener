"""ChromaDB client and collection initialization."""
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

from resume_screener.config.settings import Settings


def get_vector_store(settings: Settings) -> Chroma:
    """Create or connect to the persistent Chroma collection."""
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is not configured.")

    embeddings = OpenAIEmbeddings(
        model=settings.embedding_model,
        api_key=settings.openai_api_key,
    )
    return Chroma(
        collection_name=settings.chroma_collection_name,
        persist_directory=settings.chroma_persist_directory,
        embedding_function=embeddings,
    )
