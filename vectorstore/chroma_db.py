
from pathlib import Path
from langchain_chroma import Chroma

# Database location
DB_PATH = "vectorstore/chroma_db"


def create_vector_store(chunks, embedding_model):

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=DB_PATH,
        collection_name="company_policy"
    )

    print("Documents stored successfully in ChromaDB!")

    return vector_store


def load_vector_store(embedding_model):

    if not Path(DB_PATH).exists():
        raise FileNotFoundError("ChromaDB database not found.")

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model,
        collection_name="company_policy"
    )

    print("ChromaDB loaded successfully!")

    return vector_store
