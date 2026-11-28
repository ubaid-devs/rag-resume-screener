from resume_screener.config.settings import get_settings


def test_settings_use_defaults(monkeypatch):
    for name in (
        "OPENAI_API_KEY",
        "OPENAI_CHAT_MODEL",
        "OPENAI_EMBED_MODEL",
        "CHROMA_PERSIST_DIRECTORY",
        "CHROMA_COLLECTION_NAME",
    ):
        monkeypatch.delenv(name, raising=False)

    settings = get_settings()

    assert settings.openai_api_key is None
    assert settings.chat_model == "gpt-4o-mini"
    assert settings.embedding_model == "text-embedding-3-small"
    assert settings.chroma_persist_directory == "chroma_store"
    assert settings.chroma_collection_name == "resume_analysis"


def test_settings_read_environment(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_CHAT_MODEL", "test-model")

    settings = get_settings()

    assert settings.openai_api_key == "test-key"
    assert settings.chat_model == "test-model"
