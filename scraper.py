import requests
from bs4 import BeautifulSoup
import csv
import os

# Create data folder if it doesn't exist
os.makedirs('data', exist_ok=True)


url = 'http://books.toscrape.com/'


response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Find all the book containers
books = soup.find_all('article', class_='product_pod')

# Open the CSV file in the data folder
with open('data/books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Title', 'Price', 'Availability'])

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        availability = book.find('p', class_='instock availability').text.strip()
        writer.writerow([title, price, availability])

print("✅ Scraping complete! Data saved to 'data/books.csv'")
