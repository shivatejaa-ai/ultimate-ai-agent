from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langchain_ollama import ChatOllama

# Load the model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Define the state
class ChatState(TypedDict):
    messages: list

# Chatbot node
def chatbot(state: ChatState):
    response = llm.invoke(state["messages"])

    return {
        "messages": state["messages"] + [("ai", response.content)]
    }

# Create the graph
graph = StateGraph(ChatState)

graph.add_node("chatbot", chatbot)
graph.set_entry_point("chatbot")
graph.add_edge("chatbot", END)

# Memory
memory = MemorySaver()

app = graph.compile(checkpointer=memory)

messages = []

print("🤖 LangGraph Chatbot")
print("Type 'exit' to quit.\n")

config = {
    "configurable": {
        "thread_id": "user1"
    }
}

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    messages.append(("human", user))

    result = app.invoke(
        {"messages": messages},
        config=config
    )

    messages = result["messages"]

    print("Bot:", messages[-1][1])