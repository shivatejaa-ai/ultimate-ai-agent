from langchain_ollama import ChatOllama

from langgraph.graph import StateGraph, START
from langgraph.graph.message import MessagesState
from langgraph.checkpoint.memory import MemorySaver

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


def assistant(state: MessagesState):
    response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }


builder = StateGraph(MessagesState)

builder.add_node("assistant", assistant)

builder.add_edge(START, "assistant")

memory = MemorySaver()

graph = builder.compile(
    checkpointer=memory
)

config = {
    "configurable": {
        "thread_id": "user1"
    }
}

print("🤖 LangGraph AI Agent")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                ("human", question)
            ]
        },
        config=config
    )

    print(
        "Bot:",
        result["messages"][-1].content
    )