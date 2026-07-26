import requests
from bs4 import BeautifulSoup
from langchain_core.tools import tool


@tool
def fetch_webpage(url: str) -> str:
    """Fetch and extract text from a webpage."""

    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-US,en;q=0.9",
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10,
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted tags
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)

        if not text:
            return "No readable text found."

        return text[:4000]

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e}"

    except requests.exceptions.ConnectionError:
        return "Connection Error: Unable to reach the website."

    except requests.exceptions.Timeout:
        return "Timeout Error: Website took too long to respond."

    except Exception as e:
        return f"Error fetching webpage: {e}"