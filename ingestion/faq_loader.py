
import json
from pathlib import Path
from langchain_core.documents import Document


def load_faqs(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"FAQ file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        faq_data = json.load(file)

    documents = []

    for faq in faq_data:

        content = (
            f"Question: {faq['question']}\n"
            f"Answer: {faq['answer']}"
        )

        document = Document(
            page_content=content,
            metadata={
                "source": str(file_path),
                "question": faq["question"]
            }
        )

        documents.append(document)

    print("FAQ data loaded successfully!")
    print("Total FAQs:", len(documents))

    return documents
