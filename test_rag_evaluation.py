
import csv
import uuid

from workflow.rag_graph import ask_multi_rag
from workflow.multi_retriever import retrieve_from_multiple_sources
from retrievers.reranker import rerank_documents


# Evaluation test cases
test_cases = [
    {
        "question": "How many casual leaves do employees receive?",
        "expected_keywords": ["12", "casual"],
        "retrieval_keywords": ["casual leave"],
        "expected_source": "company_policy.pdf"
    },
    {
        "question": "How many sick leaves do employees receive?",
        "expected_keywords": ["12", "sick"],
        "retrieval_keywords": ["sick leave"],
        "expected_source": "company_policy.pdf"
    },
    {
        "question": "What is Python used for?",
        "expected_keywords": ["artificial intelligence", "automation"],
        "retrieval_keywords": ["python"],
        "expected_source": "faq_data.json"
    },
    {
        "question": "Is Python easy for beginners?",
        "expected_keywords": ["beginners", "readable syntax"],
        "retrieval_keywords": ["beginner"],
        "expected_source": "faq_data.json"
    }
]


results = []

print("\n========== ADVANCED RAG EVALUATION ==========")


for index, test in enumerate(test_cases, start=1):

    print(f"\nTest {index}: {test['question']}")

    # Step 1: Retrieve documents
    documents = retrieve_from_multiple_sources(
        test["question"]
    )

    # Step 2: Rerank documents
    ranked_documents = rerank_documents(
        test["question"],
        documents,
        top_k=3
    )

    # Step 3: Check retrieval relevance
    retrieved_text = " ".join(
        doc.page_content.lower()
        for doc in ranked_documents
    )

    retrieval_pass = any(
        keyword.lower() in retrieved_text
        for keyword in test["retrieval_keywords"]
    )

    # Step 4: Validate retrieved source
    sources = [
        str(doc.metadata.get("source", ""))
        for doc in ranked_documents
    ]

    source_pass = any(
        test["expected_source"].lower() in source.lower()
        for source in sources
    )

    # Step 5: Generate answer
    answer = ask_multi_rag(
        test["question"],
        thread_id=str(uuid.uuid4())
    )

    # Step 6: Check answer keywords
    answer_lower = answer.lower()

    matched_keywords = [
        keyword
        for keyword in test["expected_keywords"]
        if keyword.lower() in answer_lower
    ]

    answer_pass = (
        len(matched_keywords) ==
        len(test["expected_keywords"])
    )

    # Overall result
    overall_pass = (
        retrieval_pass and source_pass and answer_pass
    )

    if overall_pass:
        print("Overall Status: PASS")
    else:
        print("Overall Status: FAIL")

    print("Retrieval:", "PASS" if retrieval_pass else "FAIL")
    print("Source:", "PASS" if source_pass else "FAIL")
    print("Answer:", "PASS" if answer_pass else "FAIL")

    results.append({
        "Question": test["question"],
        "Retrieval": "PASS" if retrieval_pass else "FAIL",
        "Source": "PASS" if source_pass else "FAIL",
        "Answer": "PASS" if answer_pass else "FAIL",
        "Overall": "PASS" if overall_pass else "FAIL"
    })


# Step 7: Calculate evaluation metrics
total = len(results)

retrieval_passed = sum(
    result["Retrieval"] == "PASS" for result in results
)

source_passed = sum(
    result["Source"] == "PASS" for result in results
)

answer_passed = sum(
    result["Answer"] == "PASS" for result in results
)

overall_passed = sum(
    result["Overall"] == "PASS" for result in results
)


print("\n========== EVALUATION SUMMARY ==========")

print(f"Total Tests: {total}")
print(f"Retrieval Passed: {retrieval_passed}/{total}")
print(f"Source Validation Passed: {source_passed}/{total}")
print(f"Answer Passed: {answer_passed}/{total}")
print(f"Overall Passed: {overall_passed}/{total}")

print(
    f"Overall Pass Rate: "
    f"{(overall_passed / total) * 100:.2f}%"
)


# Step 8: Save results to CSV
with open(
    "rag_evaluation_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Question",
            "Retrieval",
            "Source",
            "Answer",
            "Overall"
        ]
    )

    writer.writeheader()
    writer.writerows(results)


print("\nEvaluation results saved to rag_evaluation_results.csv")
