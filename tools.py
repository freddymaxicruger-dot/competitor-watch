"""Herramientas que usan los subagentes."""
import re

import requests
from agents import function_tool
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; CompetitorWatch/0.1)"}


@function_tool
def web_search(query: str) -> str:
    """Busca en la web (DuckDuckGo) y devuelve titulos + URLs, uno por linea."""
    r = requests.get(
        "https://html.duckduckgo.com/html/",
        params={"q": query},
        headers=HEADERS,
        timeout=20,
    )
    soup = BeautifulSoup(r.text, "html.parser")
    out = []
    for res in soup.select(".result")[:10]:
        a = res.select_one(".result__a")
        if a and a.get("href"):
            out.append(f"{a.get_text(strip=True)} - {a['href']}")
    return "\n".join(out) or "Sin resultados"


@function_tool
def fetch_page(url: str) -> str:
    """Descarga una pagina y devuelve su texto visible (max 6000 caracteres)."""
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()
    text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    return text[:6000]
