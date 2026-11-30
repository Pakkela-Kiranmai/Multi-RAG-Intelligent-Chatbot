
from retrievers.reranker import rerank_documents
from retrievers.pdf_retriever import get_pdf_retriever

# Sample question
question = "How many casual leaves do employees receive?"

# Retrieve documents from PDF
retriever = get_pdf_retriever()
documents = retriever.invoke(question)

print("\nDocuments before reranking:", len(documents))

# Apply reranking
ranked_documents = rerank_documents(
    question,
    documents,
    top_k=2
)

# Display ranked documents
print("\n========== RERANKED DOCUMENTS ==========")

for i, document in enumerate(ranked_documents, start=1):
    print(f"\nDocument {i}:")
    print(document.page_content)
