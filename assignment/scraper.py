from urllib.parse import urljoin, urlparse
from scrapling.fetchers import Fetcher


RELEVANT_KEYWORDS = (
    "about",
    "team",
    "people",
    "portfolio",
    "investment",
    "thesis",
    "contact",
    "criteria",
    "strategy",
    "partners",
)



def fetch_page(url: str) -> dict:
    """Fetch one page and return its text and discovered links."""
    page = Fetcher.get(url, timeout=20)
    title = page.css("title::text").get().strip()
    text = page.get_all_text()
    
    links = []
    for anchor in page.css("a[href]"):
        href = anchor.attrib.get("href", "")
        label = anchor.get_all_text().strip()
        absolute_url = urljoin(url, href)
        parsed = urlparse(absolute_url)

        if parsed.scheme not in ("http", "https"):
            continue
        # Remove fragments and query parameters.
        clean_url = parsed._replace(
            fragment="", query=""
        ).geturl().rstrip("/")

        if any(word in f"{label} {parsed.path}".lower() for word in RELEVANT_KEYWORDS):
            links.append(clean_url)
    return {
        "url": url,
        "title": title,
        "text": text.strip(),
        "links": list(dict.fromkeys(links)),
    }


def scrape_website(
    url: str,
    max_pages: int = 5,
) -> list[dict]:
    """Fetch the starting page and relevant internal pages."""
    if max_pages < 1:
        raise ValueError("max_pages must be at least 1")

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("A valid HTTP or HTTPS URL is required")

    pages = []
    visited = set()
    pending = [url]

    while pending and len(pages) < max_pages:
        current_url = pending.pop(0).rstrip("/")

        if current_url in visited:
            continue

        visited.add(current_url)

        try:
            result = fetch_page(current_url)
        except Exception as exc:
            print(f"Could not fetch {current_url}: {exc}")
            continue

        pages.append(result)

        for link in result["links"]:
            if link not in visited and link not in pending:
                pending.append(link)

    return pages

url = "https://fundmomentum.vc/funds/broadwood-capital"
get = fetch_page(url)
print(get)
