"""Smoke test: open a URL in a real browser and print the page title.

Usage: python -m auditor.hello https://example.com
"""

import argparse

from playwright.sync_api import sync_playwright


def fetch_title(url: str) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=30_000)
            return page.title()
        finally:
            browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Print the title of a web page.")
    parser.add_argument("url", help="Full URL, including https://")
    args = parser.parse_args()
    print(fetch_title(args.url))


if __name__ == "__main__":
    main()
