
from langchain_chroma import Chroma
from embeddings.embedding_model import get_embedding_model


DB_PATH = "vectorstore/website_chroma_db"


def get_website_retriever():

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model,
        collection_name="website_collection"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    print("Website Retriever created successfully!")

    return retriever
