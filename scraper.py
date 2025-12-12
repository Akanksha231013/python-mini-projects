
import requests
from bs4 import BeautifulSoup
import csv

def scrape_quotes_to_csv():
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')

    quotes = soup.find_all("div", class_="quote")

    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Quote", "Author", "Tags"])

        for q in quotes:
            text = q.find("span", class_="text").get_text(strip=True)
            author = q.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in q.find_all("a", class_="tag")]
            writer.writerow([text, author, ", ".join(tags)])

    print("Scraping completed! Data stored in 'quotes.csv'.")

scrape_quotes_to_csv()
