
import logging
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from workflow.rag_graph import ask_multi_rag


# =====================================
# 1. LOGGING CONFIGURATION
# =====================================

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


# =====================================
# 2. INITIALIZE FASTAPI
# =====================================

app = FastAPI(
    title="Multi-RAG Chatbot API",
    description="Backend API for Multi-RAG Intelligent Chatbot",
    version="1.1.0"
)


# =====================================
# 3. REQUEST MODEL
# =====================================

class ChatRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Question asked by the user"
    )

    thread_id: str = Field(
        default_factory=lambda: str(uuid4()),
        min_length=1,
        max_length=100
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty.")

        return value


# =====================================
# 4. RESPONSE MODEL
# =====================================

class ChatResponse(BaseModel):

    question: str
    answer: str
    thread_id: str


# =====================================
# 5. HOME ENDPOINT
# =====================================

@app.get("/")
def home():

    return {
        "message": "Multi-RAG Chatbot API is running!"
    }


# =====================================
# 6. HEALTH CHECK ENDPOINT
# =====================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "Multi-RAG Chatbot API"
    }


# =====================================
# 7. CHAT ENDPOINT
# =====================================

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        logger.info(
            "Received question for thread: %s",
            request.thread_id
        )

        answer = ask_multi_rag(
            request.question,
            thread_id=request.thread_id
        )

        logger.info("Answer generated successfully.")

        return ChatResponse(
            question=request.question,
            answer=answer,
            thread_id=request.thread_id
        )

    except Exception:

        logger.exception("Error while processing chatbot request.")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question."
        )
