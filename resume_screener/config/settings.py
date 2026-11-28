"""Centralized application settings."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    openai_api_key: str | None
    chat_model: str
    embedding_model: str
    chroma_persist_directory: str
    chroma_collection_name: str


def get_settings() -> Settings:
    """Read settings from environment variables."""
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        chat_model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini"),
        embedding_model=os.getenv("OPENAI_EMBED_MODEL", "text-embedding-3-small"),
        chroma_persist_directory=os.getenv(
            "CHROMA_PERSIST_DIRECTORY", "chroma_store"
        ),
        chroma_collection_name=os.getenv(
            "CHROMA_COLLECTION_NAME", "resume_analysis"
        ),
    )

# """Centralized application settings."""
# import os
# from dataclasses import dataclass

# from dotenv import load_dotenv


# @dataclass(frozen=True)
# class Settings:
#     openai_api_key: str | None
#     chat_model: str
#     embedding_model: str
#     chroma_persist_directory: str
#     chroma_collection_name: str


# def get_settings() -> Settings:
#     """Load settings from the environment and optional .env file."""
#     load_dotenv()
#     return Settings(
#         openai_api_key=os.getenv("OPENAI_API_KEY"),
#         chat_model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini"),
#         embedding_model=os.getenv("OPENAI_EMBED_MODEL", "text-embedding-3-small"),
#         chroma_persist_directory=os.getenv(
#             "CHROMA_PERSIST_DIRECTORY", "chroma_store"
#         ),
#         chroma_collection_name=os.getenv(
#             "CHROMA_COLLECTION_NAME", "resume_analysis"
#         ),
#     )
