
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.prompts import get_rag_prompt
from src.conversation import get_question_rewrite_prompt
from src.retriever import create_retriever


load_dotenv()


def get_llm():

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )

    return llm


def rewrite_question(question, chat_history, llm):

    prompt = get_question_rewrite_prompt()

    formatted_prompt = prompt.invoke({
        "chat_history": chat_history,
        "question": question
    })

    response = llm.invoke(formatted_prompt)

    return response.content.strip()


def generate_answer(question, vector_store, chat_history=""):

    # Initialize LLM
    llm = get_llm()

    # Rewrite follow-up question
    standalone_question = rewrite_question(
        question,
        chat_history,
        llm
    )

    # Create retriever
    retriever = create_retriever(vector_store)

    # Retrieve relevant chunks using rewritten question
    retrieved_documents = retriever.invoke(standalone_question)

    # Combine retrieved content
    context = "\n\n".join(
        document.page_content
        for document in retrieved_documents
    )

    # Load RAG prompt
    prompt = get_rag_prompt()

    formatted_prompt = prompt.invoke({
        "context": context,
        "question": standalone_question
    })

    # Generate answer
    response = llm.invoke(formatted_prompt)

    # Extract sources
    sources = []

    for document in retrieved_documents:

        source = {
            "filename": document.metadata.get("source"),
            "file_type": document.metadata.get("file_type"),
            "page": document.metadata.get("page")
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": response.content,
        "sources": sources,
        "standalone_question": standalone_question
    }
