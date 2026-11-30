
import streamlit as st
import requests
import uuid


# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Multi-RAG Chatbot",
    page_icon="🤖",
    layout="centered"
)


# =====================================
# 2. API CONFIGURATION
# =====================================

API_URL = "http://127.0.0.1:8000/chat"


# =====================================
# 3. APPLICATION TITLE
# =====================================

st.title("🤖 Multi-RAG Intelligent Chatbot")

st.write(
    "Ask questions about company policies, "
    "Python documentation, and FAQs."
)


# =====================================
# 4. SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


# =====================================
# 5. SIDEBAR
# =====================================

with st.sidebar:

    st.header("Chat Settings")

    if st.button("New Chat"):

        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())

        st.rerun()

    st.info(
        "This chatbot uses PDF, Website, "
        "and FAQ knowledge sources."
    )

    st.caption("Connected through FastAPI Backend")


# =====================================
# 6. DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =====================================
# 7. USER INPUT
# =====================================

question = st.chat_input("Ask your question here...")


# =====================================
# 8. SEND QUESTION TO FASTAPI
# =====================================

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Get chatbot response
    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge sources..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": question,
                        "thread_id": st.session_state.thread_id
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

            except requests.exceptions.ConnectionError:

                answer = (
                    "Unable to connect to the FastAPI backend. "
                    "Please make sure the API server is running."
                )

            except requests.exceptions.Timeout:

                answer = (
                    "The request timed out. "
                    "Please try again."
                )

            except requests.exceptions.RequestException as error:

                answer = f"API Error: {error}"

            except (KeyError, ValueError):

                answer = "Invalid response received from the API."

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
