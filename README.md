# Multi-RAG Intelligent Chatbot

An intelligent chatbot that retrieves and generates context-aware answers from multiple knowledge sources using a Multi-RAG architecture.

## 🚀 Project Overview

This project uses Retrieval-Augmented Generation (RAG) to answer user queries using information from PDFs, websites, and FAQ datasets. It uses LangGraph to route queries to relevant sources and Cross-Encoder reranking to improve retrieval relevance.

## ✨ Features

- **Multi-Source RAG:** Retrieves information from PDFs, websites, and FAQ datasets.
- **Query Routing:** Uses LangGraph to select relevant knowledge sources.
- **Contextual Query Rewriting:** Understands follow-up questions using conversation context.
- **Cross-Encoder Reranking:** Improves the relevance of retrieved documents.
- **Conversation Memory:** Maintains context across multiple questions.
- **LLM Integration:** Uses Groq for response generation.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **REST API:** Provides chatbot functionality through FastAPI.
- **Interactive Interface:** Streamlit-based chatbot frontend.
- **Docker Support:** Includes Docker configuration for containerization.

## 🛠️ Tech Stack

- **Language:** Python
- **LLM:** Groq
- **Frameworks:** LangChain, LangGraph
- **RAG:** Retrieval-Augmented Generation
- **Vector Database:** ChromaDB
- **Embeddings & Reranking:** Hugging Face, Cross-Encoder
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Containerization:** Docker
- **Package Management:** uv

## 🏗️ Architecture

1. User submits a question through the Streamlit interface.
2. LangGraph analyzes and routes the query to relevant knowledge sources.
3. The selected retrievers search the corresponding ChromaDB collections.
4. Retrieved documents are reranked using a Cross-Encoder.
5. Groq LLM generates an answer using the relevant context.
6. Conversation memory supports contextual follow-up questions.
7. FastAPI provides backend API endpoints.

## 📂 Knowledge Sources

- PDF documents
- Website content
- FAQ datasets (JSON)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pakkela-Kiranmai/Multi-RAG-Intelligent-Chatbot.git
cd Multi-RAG-Intelligent-Chatbot
```

### 2. Install uv

```bash
pip install uv
```

### 3. Create a virtual environment

```bash
uv venv --python 3.12
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
uv sync
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_configured_groq_model
```

Replace the placeholders with your own Groq API key and the model configured in the project. Never upload your `.env` file to GitHub.

### 7. Run the FastAPI backend

```bash
uv run uvicorn backend.api:app --reload
```

API documentation: http://127.0.0.1:8000/docs

### 8. Run the Streamlit frontend

Open another terminal and run:

```bash
uv run streamlit run app.py
```

Open the URL displayed in your terminal, usually http://localhost:8501.

## 🐳 Docker

Build the Docker image:

```bash
docker build -t multi-rag-chatbot .
```

Run the container:

```bash
docker run --env-file .env -p 8000:8000 multi-rag-chatbot
```

## 🧪 Run Tests

```bash
uv run pytest backend/test_api.py -v
```

## 👩‍💻 Author

**Pakkela Kiranmai**

GitHub: [Pakkela-Kiranmai](https://github.com/Pakkela-Kiranmai)