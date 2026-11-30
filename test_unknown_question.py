
from workflow.rag_graph import ask_multi_rag

question = "What is the CEO's name of Northstar Solutions?"

print("\nQUESTION:", question)

answer = ask_multi_rag(
    question,
    thread_id="unknown_question_test"
)

print("\nCHATBOT ANSWER:")
print(answer)
