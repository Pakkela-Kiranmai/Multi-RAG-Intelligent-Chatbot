
from sentence_transformers import CrossEncoder

# Load Cross-Encoder model
reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_documents(
    query,
    documents,
    top_k=3,
    min_score=0.0
):

    if not documents:
        return []

    # Prepare query-document pairs
    pairs = [
        (query, document.page_content)
        for document in documents
    ]

    # Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # Sort documents by relevance score
    ranked_documents = sorted(
        zip(documents, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    print("\nReranking completed!")
    print("Documents before reranking:", len(documents))

    # Filter documents using minimum relevance score
    filtered_documents = [
        (document, float(score))
        for document, score in ranked_documents
        if float(score) >= min_score
    ]

    # Select top relevant documents
    results = [
        document
        for document, score in filtered_documents[:top_k]
    ]

    print("Minimum relevance score:", min_score)
    print("Documents meeting threshold:", len(filtered_documents))
    print("Documents after reranking:", len(results))

    if ranked_documents:
        print(
            "Highest relevance score:",
            round(float(ranked_documents[0][1]), 4)
        )

    return results
