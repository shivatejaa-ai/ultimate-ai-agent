from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

planner_prompt = """
You are an AI planner.

Break the user's request into small steps.

User Request:
{question}

Return only the numbered plan.
"""

print("🧠 Planning Agent")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    prompt = planner_prompt.format(
        question=question
    )

    response = llm.invoke(prompt)

    print("\nPlan:\n")
    print(response.content)