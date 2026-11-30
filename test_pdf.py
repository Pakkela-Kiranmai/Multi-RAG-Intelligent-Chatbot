
from ingestion.pdf_loader import load_pdf
from ingestion.text_splitter import split_documents

# PDF file location
pdf_path = "data/pdfs/company_policy.pdf"

# Step 1: Load PDF
documents = load_pdf(pdf_path)

# Step 2: Split PDF text
chunks = split_documents(documents)

# Step 3: Display first chunk
print("\n========== FIRST CHUNK ==========")

print(chunks[0].page_content)

print("\n========== METADATA ==========")

print(chunks[0].metadata)
