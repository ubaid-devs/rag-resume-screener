# RAG Resume Screener

An AI-assisted resume screening application built with Streamlit, LangChain, OpenAI, and ChromaDB. It compares a resume with supplied job requirements, generates a structured screening analysis, extracts a suitability score, and stores analysis chunks in a persistent vector database.

> **RAG status:** The current version generates and stores embeddings for previous analyses, but does not yet retrieve those embeddings to augment a later LLM response. Semantic retrieval is planned as a separate feature.

## Application Screenshots

### 1. Resume Upload and Job Requirements

Enter the target job requirements and upload a candidate's resume in PDF, DOCX, or TXT format.

![Resume Upload and Job Requirements](screenshots/01-resume-upload.png)

### 2. AI-Generated Resume Analysis

Review the candidate's relevant skills and experience, matching requirements, missing qualifications, and potential strengths identified by the AI.

![AI-Generated Resume Analysis](screenshots/02-analysis-details.png)

### 3. Suitability Score and Results

Review the generated suitability score, download the analysis report, and confirm that the analysis has been stored in ChromaDB.

![Suitability Score and Storage](screenshots/03-score-and-storage.png)

## Features

- Upload resumes in PDF, DOCX, or TXT format.
- Extract resume text.
- Compare resume content with user-provided job requirements.
- Generate an AI-assisted structured analysis.
- Extract and validate a 0–100 suitability score when present.
- Download the generated analysis.
- Split and store analysis chunks in persistent ChromaDB.
- Configure model names and storage settings through environment variables.

## Technology stack

| Area | Technology |
|---|---|
| UI | Streamlit |
| Language | Python |
| LLM orchestration | LangChain LCEL |
| Chat model | OpenAI (default: `gpt-4o-mini`) |
| Embeddings | OpenAI (default: `text-embedding-3-small`) |
| Vector database | ChromaDB |
| Document parsing | LangChain Community loaders |
| Configuration | python-dotenv |
| Testing | pytest |
| Linting | Ruff |
| CI | GitHub Actions |

## Project structure

```text
rag-resume-screener/
├── .github/
│   ├── workflows/ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   └── architecture.md
├── resume_screener/
│   ├── config/
│   ├── llm/
│   ├── services/
│   ├── ui/
│   ├── utils/
│   └── vector_store/
├── screenshots/
│   ├── 01-resume-upload.png
│   ├── 02-analysis-details.png
│   └── 03-score-and-storage.png
├── tests/
│   └── unit/
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── README.md
├── app.py
├── requirements.txt
└── requirements-dev.txt
```

## Prerequisites

- Python 3.10 or newer.
- An OpenAI API key with access to the configured models.
- pip.

## Local setup

### 1. Clone the repository

```bash
git clone https://github.com/ubaid-devs/rag-resume-screener.git
cd rag-resume-screener
```

### 2. Create and activate a virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

For development and tests:

```bash
pip install -r requirements-dev.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Add your key to `.env`:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_CHAT_MODEL=gpt-4o-mini
OPENAI_EMBED_MODEL=text-embedding-3-small
CHROMA_PERSIST_DIRECTORY=chroma_store
CHROMA_COLLECTION_NAME=resume_analysis
```

Never commit `.env` or expose API credentials in source code, logs, screenshots, or public issues.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Usage

1. Enter the job description or requirements.
2. Upload a PDF, DOCX, or TXT resume.
3. Select **Analyze resume**.
4. Review the generated analysis and suitability score.
5. Download the analysis if required.

The suitability score is an AI-generated estimate, not an objective measure of candidate quality or a hiring decision.

## Configuration

| Variable | Required | Default | Description |
|---|---|---|---|
| `OPENAI_API_KEY` | Yes | — | OpenAI API credential |
| `OPENAI_CHAT_MODEL` | No | `gpt-4o-mini` | Chat model |
| `OPENAI_EMBED_MODEL` | No | `text-embedding-3-small` | Embedding model |
| `CHROMA_PERSIST_DIRECTORY` | No | `chroma_store` | Local Chroma persistence directory |
| `CHROMA_COLLECTION_NAME` | No | `resume_analysis` | Chroma collection |

## Tests and code quality

Run unit tests:

```bash
pytest
```

Run lint checks:

```bash
ruff check .
```

Format Python files:

```bash
ruff format .
```

GitHub Actions runs linting and tests for pushes and pull requests targeting `main`.

## Data storage and privacy

ChromaDB data is stored locally in `chroma_store/`, which is excluded from Git. The application stores derived analysis chunks, not the original resume file.

Resume documents can contain sensitive personal information. Use synthetic test documents, do not commit real resumes, and assess privacy and legal requirements before using the application with real candidate data.

## Limitations

- Analysis quality depends on document extraction and model output.
- Image-only or scanned PDFs may require OCR, which is not currently included.
- The suitability score is generated by an LLM and should not be treated as an objective hiring metric.
- The application does not currently implement retrieval of stored vectors.
- Local ChromaDB storage is not configured as a production multi-user service.
- OpenAI API usage may incur charges.

## Roadmap

- [ ] Implement semantic retrieval as a separate feature.
- [ ] Add retrieval evaluation and source-grounded explanations.
- [ ] Add multiple-resume and batch screening workflows.
- [ ] Add OCR support for scanned resumes.
- [ ] Expand integration and end-to-end test coverage.
- [ ] Add deployment guidance.

## License

Distributed under the MIT License. See [LICENSE](LICENSE).

## Responsible use

This project is an educational and decision-support application. It must not be used as the sole basis for hiring, rejection, ranking, or other employment decisions. Human review is required, and users should evaluate bias, accessibility, privacy, and applicable employment laws.