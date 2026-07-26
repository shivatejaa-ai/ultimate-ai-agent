from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

# Load Llama
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load PDF
reader = PdfReader("sample.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_text(text)

documents = [
    Document(page_content=chunk)
    for chunk in chunks
]

# Create vector database
db = Chroma.from_documents(
    documents,
    embeddings,
    persist_directory="db"
)

retriever = db.as_retriever()

print("📄 PDF Chatbot")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
Answer only from the context below.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    print("\nBot:", response.content)