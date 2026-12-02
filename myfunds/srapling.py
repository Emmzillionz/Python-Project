from typing import Optional
from scrapling.fetchers import Fetcher
from urllib.parse import urljoin

TIMEOUTS = [30_000, 60_000, 120_000]


def scrape_page(url: str) -> Optional[str]:
    for timeout in TIMEOUTS:
        try:
            response = Fetcher.get(url, timeout=timeout,impersonate="chrome")
            content = response.get_all_text(strip=True,ignore_tags=("script", "style", "nav"))
            
            links = []
            for link in response.css("a[href]"):
                href = link.attrib.get("href")
                if href: links.append({"url": urljoin(url, href),"text": link.get_all_text(strip=True),})

            return {"source_url": url,"content": content,"links": links,}
        except Exception:
            if timeout == TIMEOUTS[-1]:
                raise

    return None


print(scrape_page("https://fundmomentum.vc/funds/broadwood-capital"))

