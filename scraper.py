import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/"
current_url = base_url

books_data = []

while current_url:

    print("Scraping:", current_url)

    response = requests.get(current_url)

    if response.status_code != 200:
        print("Failed to access page")
        break

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p",
            class_="price_color"
        ).text

        rating = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        product_url = urljoin(
            current_url,
            book.h3.a["href"]
        )

        books_data.append({
            "Book Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Product URL": product_url
        })

    next_button = soup.find("li", class_="next")

    if next_button:
        next_page = next_button.a["href"]
        current_url = urljoin(current_url, next_page)
    else:
        current_url = None

df = pd.DataFrame(books_data)

df.to_csv(
    "books_dataset.csv",
    index=False,
    encoding="utf-8"
)

print("\nDataset Created Successfully!")
print("Total Books Scraped:", len(df))
print(df.head())