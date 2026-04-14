# python -m pip install requests
# => get data from the web(html, json, xml)
# python -m pip install beautifulsoup4
# parse html
# from urllib import response

import requests
from bs4 import BeautifulSoup
url = "http://books.toscrape.com/"
# get html
def scrape_books(url):
    response = requests.get(url)
    if response.status_code != 200:
        return
    
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    # find all the books
    all_books = []
    
    for book in books:
        title = book.h3.a['title']
        price = book.find("p", class_='price_color').text
        currency = price[0]
        price = float(price[1:])        
        # currency = "£"if currency == "£" else "$"
        
        
        json_data = {
            "title": title,
            "currency": currency,
            "price": price,
        }
        all_books.append(json_data)
        
        # print(title, currency, price)
    return all_books


books=scrape_books(url)
with open("books.json", "w", encoding="utf-8") as f:
    import json
    json.dump(books, f, indent=4, ensure_ascii=False)
