import requests
import csv
import os
import time
from bs4 import BeautifulSoup
def already_scraped_spacenet(filename="data/raw/spacenet.csv"):
    return os.path.exists(filename) and os.path.getsize(filename) > 0
BASE_URL = "https://spacenet.tn/4-informatique?page={}"
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

CSV_FILE = "data/raw/spacenet.csv"

# -------------------------------
# Load existing products
# -------------------------------
def load_existing_products(filename=CSV_FILE):
    existing = set()
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    existing.add(row[0])
    return existing

# -------------------------------
# Save products
# -------------------------------
def save_products(products, filename=CSV_FILE):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    existing = load_existing_products(filename)

    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for p in products:
            if p["name"] not in existing:
                writer.writerow([p["name"], p["price"], p["link"]])
                existing.add(p["name"])
                print("Saved:", p["name"])

# -------------------------------
# Scraper
# -------------------------------
def scrape_spacenet(max_pages=100):
    if already_scraped_spacenet():
        print("Spacenet already scraped. Skipping scraping.")
        return
    page = 1

    while page <= max_pages:
        print(f"\nScraping Spacenet page {page}…")

        url = BASE_URL.format(page)
        response = requests.get(url, headers=HEADERS)

        if response.status_code != 200:
            print("Bad status code:", response.status_code)
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Sélecteur correct pour les produits Spacenet
        cards = soup.select("div.product-miniature.js-product-miniature")

        if not cards:
            print("No products found, stopping.")
            break

        products = []
        new_on_page = 0

        for card in cards:
            title_tag = card.select_one("h2.product_name a")
            price_tag = card.select_one("div.product-price-and-shipping span.price")

            if not title_tag:
                continue

            name = title_tag.text.strip()
            link = title_tag["href"]
            price = price_tag.text.strip() if price_tag else "No price"

            if name:
                products.append({"name": name, "price": price, "link": link})
                new_on_page += 1
                print(name, "-", price)

        if new_on_page == 0:
            print("No new products on this page, stopping early.")
            break

        save_products(products)

        page += 1
        time.sleep(1)  # délai pour ne pas surcharger le serveur

    print("Scraping finished!")
