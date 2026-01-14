from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager
import os

from app.config import settings
from app.ingest import load_and_chunk_resume
from app.vector_store import build_index, load_index
from app.rag import ResumeRAG

# Global RAG instance
rag_engine = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    global rag_engine
    
    # Check if index exists, if not build it
    if not os.path.exists(settings.INDEX_PATH):
        print("Index not found. Building index...")
        chunks = load_and_chunk_resume()
        build_index(chunks)
        print("Index built successfully.")
    else:
        print("Index found. Loading...")
    
    # Initialize RAG engine
    rag_engine = ResumeRAG()
    yield
    # Shutdown logic (if any)

app = FastAPI(title="ResumeGPT API", lifespan=lifespan)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for now, can be restricted later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    if not rag_engine:
        raise HTTPException(status_code=503, detail="RAG engine not initialized")
    
    if len(request.question) > 300:
        raise HTTPException(status_code=400, detail="Question too long (max 300 chars)")
    
    try:
        answer = rag_engine.ask(request.question)
        return AnswerResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}
