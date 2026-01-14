# ResumeGPT API

A production-ready FastAPI backend that exposes a Retrieval-Augmented Generation (RAG) API allowing users to ask questions about my resume.

## Architecture

- **Framework**: FastAPI
- **RAG Engine**: LangChain
- **Vector Store**: FAISS
- **Embeddings**: OpenAI Embeddings
- **LLM**: GPT-3.5 Turbo

## Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd resume-gpt-api
   ```

2. **Install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Environment Variables**
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=sk-...
   ```

4. **Add Resume**
   Ensure `data/myResume.pdf` exists.

## Usage

### Run Locally
```bash
uvicorn app.main:app --reload
```

### API Endpoint
**POST** `/ask`

Request:
```json
{
  "question": "What is David's experience with Python?"
}
```

Response:
```json
{
  "answer": "David has 5 years of experience with Python..."
}
```

## Deployment

### Render / Railway
1. Connect your GitHub repository.
2. Set the `OPENAI_API_KEY` environment variable.
3. The `Dockerfile` will be automatically detected and built.


