#!/usr/bin/env python3
"""Fetch all LBAL symbol wiki pages for offline reference."""

import re
import time
import urllib.request
from pathlib import Path

WIKI_BASE = "https://luck-be-a-landlord.fandom.com/wiki/"
OUTPUT_DIR = Path(__file__).parent.parent / "wiki_cache"


def fetch_page(url: str) -> str:
    """Fetch a URL and return the content."""
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return response.read().decode("utf-8")
    except Exception as e:
        print(f"  Error fetching {url}: {e}")
        return ""


def extract_symbol_links(html: str) -> list[str]:
    """Extract symbol links from the main Symbols page."""
    # Look for links like /wiki/Coin, /wiki/Cherry, etc.
    pattern = r'href="/wiki/([^"]+)"'
    matches = re.findall(pattern, html)

    # Filter to likely symbol pages (exclude common wiki pages)
    excluded = {
        "Symbols",
        "Items",
        "Special:",
        "Category:",
        "File:",
        "Help:",
        "Main_Page",
        "Wiki",
        "Community",
        "Recent",
        "Random",
        "Videos",
    }

    symbols = []
    for match in matches:
        if not any(ex in match for ex in excluded):
            # Clean up the name
            clean_name = match.replace("_", " ")
            if clean_name not in symbols:
                symbols.append(clean_name)

    return symbols


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("Fetching main Symbols page...")
    symbols_page = fetch_page(WIKI_BASE + "Symbols")

    if not symbols_page:
        print("Failed to fetch Symbols page")
        return

    # Save the main page
    (OUTPUT_DIR / "Symbols.html").write_text(symbols_page)

    # Extract symbol links
    symbols = extract_symbol_links(symbols_page)
    print(f"Found {len(symbols)} potential symbol pages")

    # Also fetch Items page
    print("Fetching Items page...")
    items_page = fetch_page(WIKI_BASE + "Items")
    if items_page:
        (OUTPUT_DIR / "Items.html").write_text(items_page)

    # Fetch each symbol page
    for i, symbol in enumerate(symbols[:100]):  # Limit to first 100
        safe_name = symbol.replace("/", "_").replace(":", "_")
        output_file = OUTPUT_DIR / f"{safe_name}.html"

        if output_file.exists():
            print(f"  [{i + 1}/{len(symbols)}] {symbol} - cached")
            continue

        print(f"  [{i + 1}/{len(symbols)}] Fetching {symbol}...")
        url = WIKI_BASE + symbol.replace(" ", "_")
        content = fetch_page(url)

        if content:
            output_file.write_text(content)

        time.sleep(0.5)  # Be nice to the server

    print(f"\nDone! Files saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
