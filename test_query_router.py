
from workflow.query_router import route_query

questions = [
    "How many casual leaves are provided?",
    "What is Python used for?",
    "Is Python easy for beginners?",
    "Compare Python's advantages with the company policy."
]

for question in questions:

    sources = route_query(question)

    print("\nQuestion:", question)
    print("Selected Sources:", sources)
