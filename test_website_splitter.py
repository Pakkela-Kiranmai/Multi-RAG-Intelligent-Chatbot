
from ingestion.website_loader import load_website
from ingestion.website_splitter import split_website_documents

# Step 1: Load website
url = "https://www.python.org/about/"

documents = load_website(url)

# Step 2: Split website content
chunks = split_website_documents(documents)

# Step 3: Display first chunk
print("\n========== FIRST WEBSITE CHUNK ==========")

print(chunks[0].page_content)

# Step 4: Display metadata
print("\n========== METADATA ==========")

print(chunks[0].metadata)
