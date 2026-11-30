
from ingestion.pdf_loader import load_pdf
from ingestion.text_splitter import split_documents
from embeddings.embedding_model import get_embedding_model
from vectorstore.chroma_db import create_vector_store

# Step 1: Load PDF
documents = load_pdf("data/pdfs/company_policy.pdf")

# Step 2: Split documents
chunks = split_documents(documents)

# Step 3: Load embedding model
embedding_model = get_embedding_model()

# Step 4: Store embeddings in ChromaDB
vector_store = create_vector_store(
    chunks,
    embedding_model
)

# Step 5: Search for relevant information
query = "How many casual leaves do employees receive?"

results = vector_store.similarity_search(
    query,
    k=3
)

# Step 6: Display search results
print("\n========== SEARCH RESULTS ==========")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Metadata:", result.metadata)

