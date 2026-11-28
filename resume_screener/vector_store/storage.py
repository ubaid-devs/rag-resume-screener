"""Persistence operations for generated resume analyses."""
import logging
from uuid import uuid4

from resume_screener.config.settings import Settings
from resume_screener.vector_store.chroma_client import get_vector_store
from resume_screener.vector_store.embeddings import split_analysis_into_chunks

logger = logging.getLogger(__name__)


def store_resume_analysis(
    analysis: str, source_name: str, settings: Settings
) -> int:
    """Embed and store an analysis; return the number of stored chunks."""
    documents = split_analysis_into_chunks(analysis)
    if not documents:
        return 0

    document_id = str(uuid4())
    for index, document in enumerate(documents):
        document.metadata.update(
            {
                "document_id": document_id,
                "source_name": source_name,
                "chunk_index": index,
                "content_type": "resume_analysis",
            }
        )

    vector_store = get_vector_store(settings)
    vector_store.add_documents(
        documents,
        ids=[f"{document_id}_chunk_{index}" for index in range(len(documents))],
    )
    logger.info("Stored %s analysis chunks", len(documents))
    return len(documents)
