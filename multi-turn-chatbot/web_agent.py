from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver


llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


search = DuckDuckGoSearchRun()


@tool
def web_search(query: str) -> str:
    """Search the web."""
    return search.run(query)


tools = [web_search]


memory = MemorySaver()


agent = create_react_agent(
    llm,
    tools,
    checkpointer=memory
)


config = {
    "configurable": {
        "thread_id": "user1"
    }
}


print("🌐 Web Search Agent")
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