from langchain.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
import os
from rich import print
import requests
from bs4 import BeautifulSoup

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

# sraping data from govt portals using BeautifulSoup and requests.
@tool
def search_government_schemes(query: str) -> str:
    """
    Search government schemes, scholarships,
    subsidies and welfare programs.
    """

    results = tavily.search(
        query=query,
        max_results=5
    )
    out = []

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
            )
    return "\n-------\n".join(out)
    # return out

@tool
def scrape_url(url: str) -> str:
    """Scrapes a government scheme portal for detailed info."""
    try:
        resp = requests.get(
            url,
            timeout=8,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        soup = BeautifulSoup(resp.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        return soup.get_text(separator=" ", strip=True)[:3000]

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
# print(scrape_url.invoke('https://socialjustice.gov.in/schemes'))
