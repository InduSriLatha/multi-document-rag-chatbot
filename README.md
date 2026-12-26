# 📚 Multi-Document RAG Chatbot

A document-based question-answering application built using Python, Streamlit, LangChain, Hugging Face Embeddings, FAISS, and Groq.

The application allows users to upload multiple PDF, DOCX, and TXT documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant document information and generate context-based answers with source references.

## 🚀 Features

- **Multi-document Upload:** Upload multiple PDF, DOCX, and TXT files.
- **Document Processing:** Extract text and preserve document metadata.
- **Text Chunking:** Split documents into smaller chunks using Recursive Character Text Splitter.
- **Semantic Search:** Generate embeddings using Hugging Face's `all-MiniLM-L6-v2` model.
- **Vector Storage:** Store and search document embeddings using FAISS.
- **Context-based Answers:** Generate answers using the Groq-hosted GPT-OSS-20B model.
- **Source References:** Display source filenames and PDF page numbers where available.
- **Follow-up Questions:** Rewrite conversational questions into standalone queries using conversation history.
- **Interactive Interface:** Chat with uploaded documents through Streamlit.

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Hugging Face Sentence Transformers
- FAISS
- Groq API
- PyPDF
- Docx2txt
- Python-dotenv

## 🏗️ Architecture

1. **Document Loading:** Extract text from uploaded PDF, DOCX, and TXT files.
2. **Text Splitting:** Divide extracted text into smaller chunks with overlap.
3. **Embedding Generation:** Convert document chunks into 384-dimensional vectors.
4. **Vector Storage:** Store embeddings in a FAISS vector store.
5. **Question Rewriting:** Use conversation history to understand follow-up questions.
6. **Retrieval:** Retrieve the five most relevant document chunks.
7. **Answer Generation:** Pass retrieved context to the language model to generate an answer.
8. **Source Display:** Display the answer with available source references.

## 📁 Project Structure

```text
multi-document-rag-chatbot/
│
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── prompts.py
│   ├── conversation.py
│   └── rag_pipeline.py
│
├── documents/
│
├── app.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/InduSriLatha/multi-document-rag-chatbot.git
cd multi-document-rag-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```
<img width="959" height="504" alt="image" src="https://github.com/user-attachments/assets/041b721b-be57-4f9d-9341-ab03f213ec35" />

<img width="959" height="506" alt="image" src="https://github.com/user-attachments/assets/c12aa282-2e73-4ccc-95b6-39e0deb4dda8" />



## 💡 Example Use Cases

- Ask questions about academic notes.
- Retrieve information from multiple study materials.
- Search technical concepts across uploaded documents.
- Ask follow-up questions about previously retrieved information.

## 🔒 Security

Keep your API key in the local `.env` file. Never commit your actual API key or other secrets to GitHub.

## 👩‍💻 Developed With

Python | Streamlit | LangChain | Hugging Face | FAISS | Groq
