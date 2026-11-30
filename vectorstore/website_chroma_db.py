
from langchain_chroma import Chroma

DB_PATH = "vectorstore/website_chroma_db"


def create_website_vector_store(chunks, embedding_model):

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=DB_PATH,
        collection_name="website_collection"
    )

    print("Website documents stored in ChromaDB successfully!")

    return vector_store
