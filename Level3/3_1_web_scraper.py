import requests
from bs4 import BeautifulSoup
import time


def scrape_website_all_articles(url, selectors):
    headers = {'User-Agent': 'Mozilla/5.0'}

    print(f"\n--- Scraping {url} ---")
    try:
        time.sleep(1)  # polite delay
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to retrieve {url}: {e}")
        return

    soup = BeautifulSoup(response.content, 'html.parser')

    scraped_articles = []

    for selector in selectors:
        elements = soup.select(selector)
        if elements:
            print(f"Found {len(elements)} elements with selector '{selector}'")
            for elem in elements:
                title = elem.get_text(strip=True)
                if title and len(title) > 5 and title not in scraped_articles:
                    scraped_articles.append(title)

    if not scraped_articles:
        print("Could not find articles with given selectors.")
    else:
        for idx, title in enumerate(scraped_articles, 1):
            print(f"[{idx}] {title}")

    print("--- Done ---")


if __name__ == "__main__":
    url = input("Enter the website URL to scrape: ").strip()
    selectors_str = input("Enter CSS selectors for headlines (comma-separated): ").strip()
    selectors = [s.strip() for s in selectors_str.split(',')]
    scrape_website_all_articles(url, selectors)
