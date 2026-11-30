
from langchain_chroma import Chroma

DB_PATH = "vectorstore/faq_chroma_db"


def create_faq_vector_store(documents, embedding_model):

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=DB_PATH,
        collection_name="faq_collection"
    )

    print("FAQ documents stored in ChromaDB successfully!")

    return vector_store
