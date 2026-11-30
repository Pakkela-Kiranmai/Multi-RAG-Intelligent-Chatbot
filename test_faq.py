
from ingestion.faq_loader import load_faqs

# Load FAQ dataset
documents = load_faqs("data/faqs/faq_data.json")

print("\n========== FIRST FAQ ==========")

print(documents[0].page_content)

print("\n========== METADATA ==========")

print(documents[0].metadata)
