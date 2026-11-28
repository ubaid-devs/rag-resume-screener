# System Architecture

## Overview

RAG Resume Screener is an AI-assisted resume screening application that compares candidate resumes against user-provided job requirements.

The application uses Streamlit for the user interface, LangChain for LLM orchestration, OpenAI for text generation and embeddings, and ChromaDB for persistent vector storage.

> **Current implementation:** The application stores embeddings of generated resume analyses in ChromaDB. Semantic retrieval and retrieval-augmented generation (RAG) are not implemented yet.

## Architecture Diagram

```mermaid
flowchart TD
    A["User"]
    B["Streamlit UI<br/>resume_screener/ui/app.py"]
    C["Resume Parser<br/>resume_screener/services/resume_parser.py"]
    D["Resume Analyzer<br/>resume_screener/services/resume_analyzer.py"]
    E["Prompt Template<br/>resume_screener/llm/prompts.py"]
    F["LangChain Chain<br/>resume_screener/llm/chains.py"]
    G["OpenAI Chat Model"]
    H["Structured Resume Analysis"]
    I["Score Extraction<br/>resume_screener/utils/scoring.py"]
    J["Text Splitter"]
    K["OpenAI Embeddings"]
    L["ChromaDB"]
    M["Analysis + Score + Download"]
    
    A -->|"Job requirements + Resume"| B
    B --> C
    C -->|"Extracted resume text"| D
    B -->|"Job requirements"| D
    D --> E
    D --> F
    E --> F
    F --> G
    G --> H
    H --> I
    H --> J
    J --> K
    K --> L
    I --> M
    H --> M
    L -.->|"Stored for future retrieval"| R["Retrieval<br/>Not implemented"]
```

## Processing Workflow

1. **User input:** The user enters job requirements and uploads a resume through the Streamlit interface.
2. **Resume parsing:** The resume parser extracts text from PDF, DOCX, or TXT files.
3. **Resume analysis:** The resume analyzer coordinates the analysis process.
4. **Prompt construction:** The prompt template provides the job requirements and extracted resume text to the LangChain chain.
5. **LLM processing:** The OpenAI chat model generates a structured resume screening analysis.
6. **Score extraction:** The suitability score is extracted and validated.
7. **Text chunking:** The generated analysis is divided into smaller chunks.
8. **Embedding generation:** OpenAI generates vector embeddings for the analysis chunks.
9. **Vector storage:** ChromaDB stores the generated embeddings and associated documents.
10. **Result presentation:** Streamlit displays the analysis, suitability score, and download option.

## Project Components

| Component | Responsibility |
|---|---|
| `config/` | Centralized application configuration |
| `ui/` | Streamlit user interface and workflow coordination |
| `services/` | Resume parsing and analysis services |
| `llm/` | Prompt templates and LangChain chain construction |
| `vector_store/` | Embedding configuration, ChromaDB initialization and storage |
| `utils/` | Score extraction and logging configuration |

## Configuration

Application settings are loaded through environment variables using `python-dotenv`.

Sensitive credentials are stored in `.env` and excluded from Git.

## Data Storage

ChromaDB uses persistent local storage in the configured directory, which defaults to `chroma_store/`.

The application stores generated analysis chunks and their embeddings, not the original uploaded resume files.

## Current Limitations

- Stored embeddings are not retrieved for subsequent analysis.
- No similarity search or retrieval-based context construction is implemented.
- The application does not yet provide source-grounded answers based on previously stored analyses.

## Future Architecture Improvements

The planned RAG implementation will introduce:

- Semantic similarity search against ChromaDB.
- Retrieval of relevant stored documents.
- Context construction using retrieved documents.
- Retrieval-augmented LLM generation.
- Evaluation of retrieval relevance and answer quality.