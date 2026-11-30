
from ingestion.website_loader import load_website
from ingestion.website_splitter import split_website_documents
from embeddings.embedding_model import get_embedding_model
from vectorstore.website_chroma_db import create_website_vector_store

# Step 1: Load website
url = "https://www.python.org/about/"
documents = load_website(url)

# Step 2: Split website
chunks = split_website_documents(documents)

# Step 3: Load embedding model
embedding_model = get_embedding_model()

# Step 4: Store website embeddings
vector_store = create_website_vector_store(
    chunks,
    embedding_model
)

# Step 5: Search website
query = "What makes Python easy to learn?"

results = vector_store.similarity_search(query, k=2)

# Step 6: Display results
print("\n========== WEBSITE SEARCH RESULTS ==========")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Source:", result.metadata["source"])
