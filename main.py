from scraper.fetcher import get_html
from scraper.parser import get_categories, get_books
from scraper.storage import save_to_csv
BASE_URL = "https://books.toscrape.com"

html = get_html(BASE_URL)
categories = get_categories(html)

for category in categories[1:]:
    category_html = get_html(category["url"])
    books = get_books(category_html)
    save_to_csv(books)