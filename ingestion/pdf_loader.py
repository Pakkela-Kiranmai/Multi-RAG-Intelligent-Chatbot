
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    loader = PyPDFLoader(str(pdf_path))

    documents = loader.load()

    print("PDF loaded successfully!")
    print("Total pages:", len(documents))

    return documents
