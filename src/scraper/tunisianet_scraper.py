import requests
import csv
import os
import time
from bs4 import BeautifulSoup
def already_scraped(filename="data/raw/tunisianet.csv"):
    return os.path.exists(filename) and os.path.getsize(filename) > 0
BASE_URL = "https://www.tunisianet.com.tn/596-informatique?page={}"
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# -------------------------------
# Save without duplicates
# -------------------------------
def save_to_csv_logic(products, filename="data/raw/tunisianet.csv"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    existing_products = set()

    # Load existing product names
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    existing_products.add(row[0])

    # Append only new products
    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for product in products:
            if product["name"] not in existing_products:
                writer.writerow([
                    product["name"],
                    product["price"],
                    product["link"]
                ])
                existing_products.add(product["name"])
                print("Saved:", product["name"])


# -------------------------------
# Scraper
# -------------------------------
def scrape_tunisianet(max_pages=16):
    if already_scraped():
        print("Tunisianet already scraped. Skipping scraping.")
        return
    page = 1
    all_products = []

    while page <= max_pages:
        print(f"\nScraping page {page}...")

        url = BASE_URL.format(page)
        response = requests.get(url, headers=HEADERS)

        if response.status_code != 200:
            print("Stopped: bad status code", response.status_code)
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Correct product selector
        cards = soup.select("article.product-miniature.js-product-miniature")

        if not cards:
            print("No more products found. Stopping.")
            break

        for card in cards:
            title_tag = card.select_one("h2.product-title a")
            price_tag = card.select_one("span.price")

            if not title_tag:
                continue

            name = title_tag.text.strip()
            link = title_tag["href"]
            price = price_tag.text.strip() if price_tag else "No price"

            print(name, "-", price)

            all_products.append({
                "name": name,
                "price": price,
                "link": link
            })

        page += 1
        time.sleep(1)  # polite delay

    print(f"\nTotal scraped this run: {len(all_products)}")
    save_to_csv_logic(all_products)


if __name__ == "__main__":
    scrape_tunisianet()