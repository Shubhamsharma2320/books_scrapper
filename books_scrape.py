import os
import requests
from bs4 import BeautifulSoup
import csv

# Path where you want CSV saved
save_path = r"C:\Users\JK TECH COMPUTER\Desktop\ws portfolio\books.csv"

# Base URL
base_url = "http://books.toscrape.com/catalogue/page-{}.html"

# CSV file setup
with open(save_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Availability"])  # headers

    # Loop through all 50 pages
    for page in range(1, 51):
        url = base_url.format(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            availability = book.find("p", class_="instock availability").text.strip()

            writer.writerow([title, price, availability])

print("✅ Scraping completed! Data saved to:", save_path)
