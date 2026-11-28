"""Text chunking and embedding-store preparation."""
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_analysis_into_chunks(analysis: str) -> list[Document]:
    """Split an analysis into overlapping documents for vector storage."""
    if not analysis.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    return splitter.create_documents([analysis])
