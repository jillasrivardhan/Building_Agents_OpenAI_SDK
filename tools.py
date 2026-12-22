
from agents.tool import function_tool
from ddgs import DDGS

@function_tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@function_tool
def web_search(query: str) -> list[dict[str, str | None]]:
    """Search the web for a query and return the results."""
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=3)
        return[
               {
                        "title": result.get("title"),
                        "url": result.get("href"),
                        "snippet": result.get("body")
                     }
                     for result in results
              ]
    