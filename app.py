
import streamlit as st

from src.document_loader import load_document
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.rag_pipeline import generate_answer


# Page configuration
st.set_page_config(
    page_title="Multi-Document RAG Chatbot",
    page_icon="📚",
    layout="wide"
)


# Application title
st.title("📚 Multi-Document RAG Chatbot")

st.write(
    "Upload multiple documents and ask questions "
    "based on their content."
)


# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar: Document upload
with st.sidebar:

    st.header("Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF, DOCX or TXT files",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    process_button = st.button(
        "Process Documents",
        use_container_width=True
    )


# Process uploaded documents
if process_button:

    if not uploaded_files:
        st.warning("Please upload at least one document.")

    else:

        with st.spinner("Processing documents..."):

            documents = []

            for uploaded_file in uploaded_files:
                loaded_documents = load_document(uploaded_file)
                documents.extend(loaded_documents)

            chunks = split_documents(documents)

            embedding_model = get_embedding_model()

            st.session_state.vector_store = create_vector_store(
                chunks,
                embedding_model
            )

            st.session_state.messages = []

        st.success(
            f"Successfully processed {len(uploaded_files)} documents "
            f"into {len(chunks)} chunks!"
        )


# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
question = st.chat_input("Ask a question about your documents...")

if question:

    if st.session_state.vector_store is None:

        st.warning("Please upload and process documents first.")

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Generating answer..."):

                # Prepare previous conversation history
                chat_history = ""

                for message in st.session_state.messages[:-1]:

                    chat_history += (
                        f"{message['role']}: {message['content']}\n"
                    )


                # Generate answer using conversation history
                result = generate_answer(
                    question,
                    st.session_state.vector_store,
                    chat_history
                )

                # Display interpreted question
                st.caption(
                    f"Interpreted question: {result['standalone_question']}"
                )

                st.markdown(result["answer"])

                st.markdown("**Sources:**")

                for source in result["sources"]:

                    citation = source["filename"]

                    if source["page"] is not None:
                        citation += f" — Page {source['page']}"

                    st.caption(citation)

        st.session_state.messages.append({
            "role": "assistant",
            "content": result["answer"]
        })
