# Architecture

## Current application flow

1. The Streamlit UI accepts job requirements and a PDF, DOCX, or TXT resume.
2. The resume parser extracts text using LangChain community document loaders.
3. The analysis service invokes an LCEL chain with an OpenAI chat model.
4. The UI displays and offers a download of the generated analysis.
5. The storage service splits the analysis, creates embeddings, and stores
   chunks in a persistent ChromaDB collection.

## Module responsibilities

- `config/`: environment-backed settings.
- `ui/`: Streamlit presentation and user interaction.
- `services/`: resume parsing and screening use cases.
- `llm/`: prompt templates and LCEL chain construction.
- `vector_store/`: ChromaDB, embeddings, chunking, and storage.
- `utils/`: logging and score extraction.

## RAG scope

The current application stores generated analyses as vectors. It does not
yet retrieve stored chunks and inject them into a subsequent LLM request.
Retrieval-augmented generation is intentionally a separate future feature.

## Security and privacy

Resume content may contain personal information. Use synthetic test data,
avoid retaining real candidate documents, protect API credentials, and
review applicable privacy requirements before deploying this application.
