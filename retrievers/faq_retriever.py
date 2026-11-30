
from langchain_chroma import Chroma
from embeddings.embedding_model import get_embedding_model


DB_PATH = "vectorstore/faq_chroma_db"


def get_faq_retriever():

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model,
        collection_name="faq_collection"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    print("FAQ Retriever created successfully!")

    return retriever
