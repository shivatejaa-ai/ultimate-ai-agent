import streamlit as st
import os

from smart_agent import agent, config
from memory import get_memories, save_memory

st.set_page_config(page_title="AI Agent")

st.title("🤖 My AI Agent")
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type="pdf"
)

if uploaded_file is not None:

    os.makedirs("documents", exist_ok=True)

    pdf_path = os.path.join(
        "documents",
        uploaded_file.name
    )

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    from rag import load_pdf

    load_pdf(pdf_path)

    st.success("PDF uploaded successfully!")

question = st.chat_input("Ask anything")

if question:

    # Automatically save personal facts
    if question.lower().startswith(("remember", "my ")):
        save_memory("user1", question)

    st.chat_message("user").write(question)

    memories = get_memories("user1")
    memory_text = "\n".join(memories)

    prompt = f"""
You are a helpful AI assistant.

Previous memories about the user:
{memory_text}

Use these memories only if they are relevant to answer the user's question.

User question:
{question}
"""

    from tools import pdf_search

    # Route PDF requests directly to the PDF tool
    if uploaded_file is not None and (
        "pdf" in question.lower()
        or "document" in question.lower()
        or "summar" in question.lower()
    ):
        answer = pdf_search.invoke({"question": question})
        st.chat_message("assistant").write(answer)
        st.stop()

    result = agent.invoke(
        {
            "messages": [
                ("human", prompt)
            ]
        },
        config=config,
    )

    answer = result["messages"][-1].content
    st.chat_message("assistant").write(answer)