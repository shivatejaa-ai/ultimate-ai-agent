current_retriever = None


def set_retriever(retriever):
    global current_retriever
    current_retriever = retriever


def get_current_retriever():
    return current_retriever