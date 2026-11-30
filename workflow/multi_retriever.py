
from workflow.query_router import route_query

from retrievers.pdf_retriever import get_pdf_retriever
from retrievers.website_retriever import get_website_retriever
from retrievers.faq_retriever import get_faq_retriever


def retrieve_from_multiple_sources(query):

    # Step 1: Identify the required sources
    selected_sources = route_query(query)

    print("\nSelected Sources:", selected_sources)

    # Step 2: Map sources to retriever functions
    retriever_functions = {
        "pdf": get_pdf_retriever,
        "website": get_website_retriever,
        "faq": get_faq_retriever
    }

    all_results = []

    # Step 3: Retrieve information from selected sources
    for source in selected_sources:

        print(f"\nSearching {source.upper()}...")

        retriever = retriever_functions[source]()

        results = retriever.invoke(query)

        all_results.extend(results)

    # Step 4: Return combined results
    print("\nTotal retrieved documents:", len(all_results))

    return all_results
