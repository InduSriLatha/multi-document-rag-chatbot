import os
import tempfile
from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)

def load_document(uploaded_file):

    """
    Extract text from PDF, TXT, and DOCX files.

    Returns a list of LangChain Document objects
    with source metadata.
    """
    filename=uploaded_file.name
    extension=os.path.splitext(filename)[1].lower()

    supported_documents=[".pdf",".txt",".docx"]
    if extension not in supported_documents:
        raise ValueError(f"Unsupported File Format: {extension}")
    
    file=uploaded_file.getvalue()

    with tempfile.NamedTemporaryFile(
        suffix=extension, delete=False
    ) as temp_file:
        temp_file.write(file)
        temp_path=temp_file.name
    try:
        if extension==".pdf":
            documents=PyPDFLoader(temp_path).load()
            for doc in documents:
                doc.metadata["page"]=(doc.metadata.get("page",0)+1)
                doc.metadata["source"]=filename
                doc.metadata["file_type"]="pdf"
        elif extension==".txt":
            documents=TextLoader(temp_path).load()
            for doc in documents:
                doc.metadata["source"]=filename
                doc.metadata["file_type"]="txt"
        else:
            documents=Docx2txtLoader(temp_path).load()
            for doc in documents:
                doc.metadata["source"]=filename
                doc.metadata["file_type"]="docx"
        return documents
    finally:
        os.remove(temp_path)