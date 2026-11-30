
import os
from typing import TypedDict, Annotated

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_core.messages import (
    AnyMessage,
    HumanMessage,
    AIMessage
)

from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

from workflow.multi_retriever import retrieve_from_multiple_sources
from retrievers.reranker import rerank_documents


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

if not api_key or not model_name:
    raise ValueError(
        "GROQ_API_KEY or GROQ_MODEL is missing in .env"
    )


# ==========================================
# 2. INITIALIZE GROQ LLM
# ==========================================

llm = ChatGroq(
    model=model_name,
    temperature=0,
    api_key=api_key
)


# ==========================================
# 3. DEFINE WORKFLOW STATE
# ==========================================

class RAGState(TypedDict):
    question: str
    rewritten_question: str
    documents: list
    answer: str
    messages: Annotated[list[AnyMessage], add_messages]


# ==========================================
# 4. QUERY REWRITING NODE
# ==========================================

def rewrite_query_node(state: RAGState):

    question = state["question"]
    messages = state.get("messages", [])

    # First question does not need rewriting
    if not messages:
        return {
            "rewritten_question": question
        }

    history = ""

    for message in messages:

        if isinstance(message, HumanMessage):
            history += f"\nUser: {message.content}"

        elif isinstance(message, AIMessage):
            history += f"\nAssistant: {message.content}"

    prompt = f"""
You are a query rewriting assistant.

Use the conversation history to understand the
current user question.

Rewrite the current question as a standalone question
that can be understood without previous messages.

Rules:
1. Preserve the original meaning.
2. Do not answer the question.
3. Do not add unsupported information.
4. Return only the rewritten question.

Conversation History:
{history}

Current Question:
{question}

Standalone Question:
"""

    response = llm.invoke(prompt)

    rewritten_question = response.content.strip()

    print("\nOriginal Question:", question)
    print("Rewritten Question:", rewritten_question)

    return {
        "rewritten_question": rewritten_question
    }


# ==========================================
# 5. DOCUMENT RETRIEVAL NODE
# ==========================================

def retrieve_node(state: RAGState):

    question = state["rewritten_question"]

    print("\nSearching using:", question)

    documents = retrieve_from_multiple_sources(question)

    return {
        "documents": documents
    }


# ==========================================
# 6. DOCUMENT RERANKING NODE
# ==========================================

def rerank_node(state: RAGState):

    question = state["rewritten_question"]
    documents = state["documents"]

    ranked_documents = rerank_documents(
        question,
        documents,
        top_k=3,
        min_score=0.0
    )

    return {
        "documents": ranked_documents
    }


# ==========================================
# 7. CONDITIONAL ROUTING
# ==========================================

def route_after_rerank(state: RAGState):

    if state["documents"]:
        print("\nRelevant documents found!")
        return "generate"

    print("\nNo relevant documents found!")
    return "fallback"


# ==========================================
# 8. ANSWER GENERATION NODE
# ==========================================

def generate_node(state: RAGState):

    question = state["question"]
    documents = state["documents"]
    messages = state.get("messages", [])

    # Prepare retrieved context
    context = ""

    for i, document in enumerate(documents, start=1):

        source = document.metadata.get(
            "source", "Unknown"
        )

        page = document.metadata.get("page", None)

        context += f"\nDocument {i}\n"
        context += f"Source: {source}\n"

        if page is not None:
            context += f"Page: {page + 1}\n"

        context += document.page_content + "\n"

    # Build conversation history
    conversation_history = ""

    for message in messages:

        if isinstance(message, HumanMessage):
            conversation_history += f"\nUser: {message.content}"

        elif isinstance(message, AIMessage):
            conversation_history += f"\nAssistant: {message.content}"

    prompt = f"""
You are an intelligent Multi-RAG assistant.

Use the conversation history to understand follow-up questions.

Answer using only the retrieved context.
Do not invent information.
If the context is insufficient, clearly say so.
Mention actual source names and PDF page numbers when available.

Previous Conversation:
{conversation_history}

Current User Question:
{question}

Retrieved Context:
{context}

Provide a clear and simple answer followed by a Sources section.
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "messages": [
            HumanMessage(content=question),
            AIMessage(content=response.content)
        ]
    }


# ==========================================
# 9. FALLBACK NODE
# ==========================================

def fallback_node(state: RAGState):

    question = state["question"]

    answer = (
        "I'm sorry, but I couldn't find relevant information "
        "in the available knowledge sources to answer your question. "
        "Please try asking something related to the available documents."
    )

    print("\nReturning fallback response.")

    return {
        "answer": answer,
        "messages": [
            HumanMessage(content=question),
            AIMessage(content=answer)
        ]
    }


# ==========================================
# 10. BUILD LANGGRAPH WORKFLOW
# ==========================================

graph_builder = StateGraph(RAGState)

# Register nodes
graph_builder.add_node("rewrite", rewrite_query_node)
graph_builder.add_node("retrieve", retrieve_node)
graph_builder.add_node("rerank", rerank_node)
graph_builder.add_node("generate", generate_node)
graph_builder.add_node("fallback", fallback_node)

# Entry point
graph_builder.set_entry_point("rewrite")

# Normal workflow
graph_builder.add_edge("rewrite", "retrieve")
graph_builder.add_edge("retrieve", "rerank")

# Conditional routing
graph_builder.add_conditional_edges(
    "rerank",
    route_after_rerank,
    {
        "generate": "generate",
        "fallback": "fallback"
    }
)

# End points
graph_builder.add_edge("generate", END)
graph_builder.add_edge("fallback", END)


# ==========================================
# 11. ADD CONVERSATION MEMORY
# ==========================================

memory = MemorySaver()

rag_graph = graph_builder.compile(
    checkpointer=memory
)


# ==========================================
# 12. MAIN CHATBOT FUNCTION
# ==========================================

def ask_multi_rag(question, thread_id="user_1"):

    result = rag_graph.invoke(
        {
            "question": question,
            "rewritten_question": "",
            "documents": [],
            "answer": "",
            "messages": []
        },
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    return result["answer"]
