#This file takes the raw html string and returns structured data. 
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com"

def get_categories(html):
    soup = BeautifulSoup(html, "html.parser") #takes the html from the previous fetch and converts into a navigable tree.  

    sidebar = soup.find("div", class_ = "side_categories")
    links = sidebar.find_all("a")

    categories = []
    for link in links:
        name = link.text.strip()
        url = base_url + "/catalogue/category/books/" + link["href"].split("/")[-2]+ "/index.html" #Gets the category label
        categories.append({"name": name, "url": url})
    return categories


def get_books(html):
    
    soup = BeautifulSoup(html, "html.parser")
    print(soup.find_all("article"))
    books = []
    for article in soup.find_all("article", class_="product_pod"):
        title = article.find("h3").find("a")["title"]
        price = article.find("p", class_= "price_color").text.strip()
        rating = article.find("p", class_= "star-rating")["class"][1]
        url = base_url + "/catalogue/" + article.find("h3").find("a")["href"].split("../")[-2]+"index.html"


        books.append({
            "title": title,
            "price": price,
            "rating":rating,
            "url": url
        })
    return books

