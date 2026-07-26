from langchain_core.tools import tool
import wikipedia

from retriever_manager import get_current_retriever
from memory import save_memory, get_memories


# ---------------- Calculator ----------------

@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression."""
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid expression."


# ---------------- Wikipedia ----------------

@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia."""
    try:
        return wikipedia.summary(query, sentences=3)
    except Exception as e:
        return str(e)


# ---------------- PDF Search ----------------

@tool
def pdf_search(question: str) -> str:
    """Search the uploaded PDF."""

    print(">>> PDF SEARCH TOOL CALLED <<<")

    retriever = get_current_retriever()

    if retriever is None:
        return "Please upload a PDF first."

    docs = retriever.invoke(question)

    if not docs:
        return "No information found."

    return "\n\n".join(doc.page_content for doc in docs[:5])

# ---------------- Remember ----------------

@tool
def remember(info: str) -> str:
    """Save information permanently."""

    save_memory("user1", info)

    return "Memory saved."


# ---------------- Recall ----------------

@tool
def recall(query: str) -> str:
    """Recall previously saved memories."""

    memories = get_memories("user1")

    if not memories:
        return "No memories stored."

    return "\n".join(memories)