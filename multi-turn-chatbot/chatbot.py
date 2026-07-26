from langchain_ollama import ChatOllama

# Create the model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Conversation memory
messages = []

print("🤖 Multi-Turn Chatbot (Ollama)")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    messages.append(("human", user))

    response = llm.invoke(messages)

    print("Bot:", response.content)

    messages.append(("ai", response.content))