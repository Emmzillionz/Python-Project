from urllib.parse import urlparse
import json
import re
from pathlib import Path
from scraper import scrape_website
from extractor import extract_investor


INVESTOR_URLS = [
    "https://www.openvc.app/fund/ifund%20foundation",
    "https://www.vcsheet.com/fund/01-advisors-fund",
    "https://fundmomentum.vc/funds/bonfire-ventures-iv",
    ""
]

MAX_PAGES_PER_SITE = 5
OUTPUT_FILE = "investors.json"


def safe_filename(url: str) -> str:
    host = urlparse(url).hostname or "investor"
    return re.sub(r"[^a-zA-Z0-9_-]", "_", host)


def run_agent(url: str) -> dict | None:
    print(f"\nProcessing: {url}")

    try:
        pages = scrape_website(
            url,
            max_pages=MAX_PAGES_PER_SITE,
        )

        if not pages:
            print("No pages could be fetched.")
            return None

        investor = extract_investor(pages)

        # Omit empty/default fields, including an empty investor list.
        data = investor.model_dump(
            mode="json",
            exclude_none=True,
            exclude_defaults=True,
        )

        print(f"Extracted: {data.get('full_name', url)}")
        print(
            "Individual investors found:",
            len(data.get("list_of_investors", [])),
        )

        return data

    except Exception as exc:
        print(f"Failed to process {url}: {exc}")
        return None


def main():
    if not INVESTOR_URLS:
        print("Add investor URLs to INVESTOR_URLS first.")
        return

    results = []

    for url in INVESTOR_URLS:
        result = run_agent(url)

        if result is not None:
            results.append(result)

    output_path = Path(OUTPUT_FILE)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(f"\nCompleted. Saved {len(results)} records to {output_path}")

if __name__ == "__main__":
    main()
