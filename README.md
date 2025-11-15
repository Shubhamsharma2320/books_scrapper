# 📚 Books Scraper (Python Web Scraping Project)

This project scrapes book details from **books.toscrape.com**, a demo
website for practicing web scraping.

## 🔍 Features

-   Scrapes all 50 pages\
-   Extracts:
    -   Title\
    -   Price\
    -   Availability\
-   Saves all data into a **CSV file**

## 🛠 Technologies Used

-   Python\
-   Requests\
-   BeautifulSoup\
-   CSV

## 🚀 How to Run

### 1️⃣ Install required libraries

``` bash
pip install requests beautifulsoup4
```

### 2️⃣ Run the script

``` bash
python scrape_books.py
```

### 3️⃣ Output

A file **books.csv** is generated containing all scraped book data.

## 📁 Project Structure

    books-scraper/
    │── scrape_books.py
    │── README.md
    │── books.csv   (generated after running the script)
    └── assets/     (optional images or screenshots)

## 📌 Notes

-   This project is for learning & practicing scraping.
-   Website used: http://books.toscrape.com (public demo site)
