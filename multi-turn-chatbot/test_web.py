from web_tools import fetch_webpage

result = fetch_webpage.invoke(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
)

print(result[:1000])