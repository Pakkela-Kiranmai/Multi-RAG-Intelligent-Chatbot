
from ingestion.website_loader import load_website

url = "https://www.python.org/about/"

documents = load_website(url)

print("\n========== WEBSITE CONTENT ==========")

print(documents[0].page_content[:1500])

print("\n========== METADATA ==========")

print(documents[0].metadata)
