from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import tempfile
import os

from retriever_manager import set_retriever

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


def load_pdf(pdf_path):
    """Load a PDF and make it searchable."""

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks = splitter.split_text(text)

    docs = [Document(page_content=chunk) for chunk in chunks]

    # Create a brand-new temporary vector database
    temp_dir = tempfile.mkdtemp()

    db = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=temp_dir,
    )

    retriever = db.as_retriever()

    # Store the latest retriever
    set_retriever(retriever)

    return retriever