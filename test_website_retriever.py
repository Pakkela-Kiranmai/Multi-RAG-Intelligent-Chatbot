
from retrievers.website_retriever import get_website_retriever

# Step 1: Create website retriever
retriever = get_website_retriever()

# Step 2: Ask a question
query = "What makes Python easy to learn?"

# Step 3: Retrieve relevant documents
results = retriever.invoke(query)

# Step 4: Display results
print("\n========== WEBSITE RETRIEVER RESULTS ==========")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Source:", result.metadata["source"])
