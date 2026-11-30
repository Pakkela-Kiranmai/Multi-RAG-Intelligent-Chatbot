from retrievers.pdf_retriever import get_pdf_retriever

# Step 1: Create PDF retriever
retriever = get_pdf_retriever()

# Step 2: Ask a question
query = "How many sick leaves do employees receive?"

# Step 3: Retrieve relevant documents
results = retriever.invoke(query)

# Step 4: Display results
print("\n========== PDF RETRIEVER RESULTS ==========")

for i, document in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", document.page_content)
    print("Page:", document.metadata.get("page_label"))