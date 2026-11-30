from workflow.rag_graph import ask_multi_rag

thread_id = "conversation_1"

questions = [
    "How many casual leaves do employees receive?",
    "What about the other type?"
]

for question in questions:

    print("\nUSER:", question)

    answer = ask_multi_rag(
        question,
        thread_id=thread_id
    )

    print("\nCHATBOT:", answer)