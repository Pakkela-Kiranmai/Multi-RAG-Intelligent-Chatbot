
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_website_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print("Website text splitting completed!")
    print("Total website chunks:", len(chunks))

    return chunks
