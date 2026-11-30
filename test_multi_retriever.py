
from workflow.multi_retriever import retrieve_from_multiple_sources

# Test a question that needs multiple knowledge sources
query = "Compare Python's advantages with the company policy."

# Retrieve information
results = retrieve_from_multiple_sources(query)

# Display combined results
print("\n========== MULTI-RAG SEARCH RESULTS ==========")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Metadata:", result.metadata)
