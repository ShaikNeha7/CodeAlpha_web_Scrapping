import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Website URL
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# Store all book details
book_data = []

# Scrape all 50 pages
for page in range(1, 51):

    url = base_url.format(page)

    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            title = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).text.strip()

            price = price.replace("Â£", "£")

            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            rating = book.find(
                "p", class_="star-rating"
            )["class"][1]

            book_data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability
            })

        print(f"Page {page} scraped successfully!")

    else:
        print(f"Failed to scrape page {page}")

    time.sleep(0.5)

# Create DataFrame
df = pd.DataFrame(book_data)

# Save CSV file
df.to_csv(
    "../02_Dataset/books_data.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nWeb scraping completed!")
print("Total books scraped:", len(df))
print("Dataset saved successfully!")