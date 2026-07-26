from langchain_ollama import ChatOllama
from langchain_core.tools import tool
import wikipedia

from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver


# Load Llama 3.2
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# Calculator Tool
@tool
def calculator(expression: str) -> str:
    """
    Evaluate a mathematical expression.
    Example: 25*40 or 100/4
    """
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid expression."
   

@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia and return a summary."""
    try:
        return wikipedia.summary(query, sentences=3)
    except Exception as e:
        return str(e)

# Register tools
tools = [
    calculator,
    wikipedia_search
]
# Memory
memory = MemorySaver()

# Create AI Agent
agent = create_react_agent(
    model=llm,
    tools=tools,
    checkpointer=memory
)

config = {
    "configurable": {
        "thread_id": "user1"
    }
}

print("🤖 AI Tool Agent")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    result = agent.invoke(
        {
            "messages": [
                ("human", question)
            ]
        },
        config=config
    )

    print("\nBot:", result["messages"][-1].content)