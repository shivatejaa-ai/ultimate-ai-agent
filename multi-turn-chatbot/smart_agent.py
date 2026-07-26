from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from tools import (
    calculator,
    wikipedia_search,
    pdf_search,
    remember,
    recall,
)

from web_tools import fetch_webpage
from search_tools import web_search


# Load Llama
llm = ChatOllama(
    model="llama3.2",
    temperature=0,
)


# Planner Tool
@tool
def planner(task: str) -> str:
    """Create a step-by-step plan."""

    prompt = f"""
Break this task into numbered steps.

Task:
{task}
"""

    return llm.invoke(prompt).content


# Register all tools
tools = [
    calculator,
    wikipedia_search,
    planner,
    pdf_search,
    remember,
    recall,
    fetch_webpage,
    web_search,
]


# Memory
memory = MemorySaver()


# Create Agent
agent = create_react_agent(
    llm,
    tools,
    checkpointer=memory,
)


# Configuration
config = {
    "configurable": {
        "thread_id": "user1",
    }
}