from langchain_core.tools import tool
from duckduckgo_search import DDGS


@tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo."""

    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))

        if not results:
            return "No results found."

        output = ""

        for i, result in enumerate(results, 1):
            output += (
                f"{i}. {result['title']}\n"
                f"{result['href']}\n"
                f"{result['body']}\n\n"
            )

        return output

    except Exception as e:
        return f"Search error: {e}"