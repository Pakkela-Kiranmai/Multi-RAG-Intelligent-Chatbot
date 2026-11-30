
def route_query(query):

    query = query.lower()

    selected_sources = []

    pdf_keywords = [
        "company policy",
        "employee",
        "leave",
        "salary",
        "attendance",
        "remote work",
        "handbook"
    ]

    website_keywords = [
        "python.org",
        "website",
        "documentation",
        "download python",
        "python language",
        "programming language",
        "what is python used for",
        "python used for",
        "applications of python"
    ]

    faq_keywords = [
        "what is python",
        "machine learning",
        "pip",
        "beginner",
        "advantages of python",
        "python's advantages",
        "python advantages",
        "object-oriented programming"
    ]

    if any(keyword in query for keyword in pdf_keywords):
        selected_sources.append("pdf")

    if any(keyword in query for keyword in website_keywords):
        selected_sources.append("website")

    if any(keyword in query for keyword in faq_keywords):
        selected_sources.append("faq")

    if not selected_sources:
        selected_sources = ["pdf", "website", "faq"]

    return selected_sources
