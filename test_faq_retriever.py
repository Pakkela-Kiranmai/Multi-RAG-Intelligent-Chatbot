
from retrievers.faq_retriever import get_faq_retriever

# Step 1: Create FAQ retriever
retriever = get_faq_retriever()

# Step 2: Ask a question
query = "Is Python suitable for beginners?"

# Step 3: Retrieve relevant FAQs
results = retriever.invoke(query)

# Step 4: Display results
print("\n========== FAQ RETRIEVER RESULTS ==========")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Question:", result.metadata["question"])
