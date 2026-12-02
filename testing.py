from urllib.parse import urljoin, urlparse
from scrapling import Fetcher
from scrapling.spiders import LinkExtractor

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
    urls = list(LinkExtractor(allow_domains=urlparse(url).netloc).extract(page))
    for link in page.css("a[href]"):
        href = link.attrib.get("href", "")
        label = link.get_all_text(strip=True)
        if not href:
            continue

        absolute_url = urljoin(url, href)
        parsed = urlparse(absolute_url)

        if parsed.scheme not in ("http", "https"):
            continue

        # Remove fragments and query parameters.
        clean_url = parsed._replace(
            fragment="", query=""
        ).geturl().rstrip("/")

        if any(
            word in f"{label} {parsed.path}".lower()
            for word in RELEVANT_KEYWORDS
        ):
            links.append(clean_url)

    return {
        "url": url,
        "title": title,
        "text": text.strip(),
        "links": list(dict.fromkeys(links)),
    }

def test(url):
    page = Fetcher.get(url, timeout=20)
    title = page.css("title::text").get().strip()
    text = page.get_all_text(strip=True, ignore_tags=("script", "style", "nav"))
    urls = list(LinkExtractor(allow_domains=urlparse(url).netloc).extract(page))
    return {"title": title,
            "text": text,
            "urls": urls
            }

url = "https://fundmomentum.vc/funds/broadwood-capital"

result = fetch_page(url)
print(result)