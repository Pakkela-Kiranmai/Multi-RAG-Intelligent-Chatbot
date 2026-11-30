from embeddings.embedding_model import get_embedding_model
from vectorstore.chroma_db import load_vector_store


def get_pdf_retriever():

    # Load embedding model
    embedding_model = get_embedding_model()

    # Load existing ChromaDB
    vector_store = load_vector_store(embedding_model)

    # Create retriever
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    print("PDF Retriever created successfully!")

    return retriever