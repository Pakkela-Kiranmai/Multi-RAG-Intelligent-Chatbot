from workflow.rag_graph import ask_multi_rag

questions = [
    "How many casual leaves do employees receive?",
    "What is Python used for?",
    "Is Python easy for beginners?"
]

for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    answer = ask_multi_rag(question)

    print("\nANSWER:")
    print(answer)