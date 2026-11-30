
from ingestion.faq_loader import load_faqs
from embeddings.embedding_model import get_embedding_model
from vectorstore.faq_chroma_db import create_faq_vector_store

# Step 1: Load FAQs
documents = load_faqs("data/faqs/faq_data.json")

# Step 2: Load embedding model
embedding_model = get_embedding_model()

# Step 3: Store FAQ embeddings
vector_store = create_faq_vector_store(
    documents,
    embedding_model
)

# Step 4: Search FAQs
query = "Is Python suitable for beginners?"

results = vector_store.similarity_search(query, k=3)

# Step 5: Display results
print("\n========== FAQ SEARCH RESULTS ==========")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Question:", result.metadata["question"])
