import requests
from bs4 import BeautifulSoup
import csv
import pandas as p
import numpy

url = r"https://www.smartprix.com/mobiles"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36",
    "Referer": "https://www.getmyuni.com/all-colleges"
}


def scrape_products():
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print("Access Granted. Status Code:", response.status_code)
        else:
            print("Unexpected Status Code:", response.status_code)
    except requests.exceptions.RequestException as e:
        print("Error:", e)
        raise

    scrap = BeautifulSoup(response.content, "html.parser")

    name = scrap.find_all("a", class_="name clamp-2")
    product_Name = []
    for i in name:
        product_Name.append(i.text)

    price = scrap.find_all("span", class_="price")
    product_price = []
    for i in price:
        product_price.append(i.text)

    rating = scrap.find_all("span", class_="sm-rating")
    product_rating = []
    for i in rating:
        value = i["style"].split(":")[1].replace(";", "")
        product_rating.append(float(value))

    discount = scrap.find_all("span", class_="sm-pdrop red")
    Product_Discount = []
    for i in discount:
        Product_Discount.append(i.text)

    storage = scrap.find_all("ul", class_="sm-feat specs")
    product_storage = []
    for i in storage:
        product_storage.append(i.text)

    product_urls = []
    for link in scrap.find_all("a", href=True):
        url_value = link["href"]
        if url_value.startswith("/mobiles/") and "ppd" in url_value:
            product_urls.append("https://www.smartprix.com" + url_value)

    category = []
    for name_value in product_Name:
        if "Samsung" in name_value:
            category.append("Samsung")
        elif "Apple" in name_value or "iPhone" in name_value:
            category.append("Apple")
        elif "OnePlus" in name_value:
            category.append("OnePlus")
        elif "Xiaomi" in name_value or "Redmi" in name_value or "Mi" in name_value:
            category.append("Xiaomi")
        elif "Realme" in name_value:
            category.append("Realme")
        elif "Vivo" in name_value:
            category.append("Vivo")
        elif "Oppo" in name_value:
            category.append("Oppo")
        elif "Motorola" in name_value or "Moto" in name_value:
            category.append("Motorola")
        elif "Google Pixel" in name_value or "Pixel" in name_value:
            category.append("Google")
        elif "Nothing" in name_value:
            category.append("Nothing")
        else:
            category.append("Other")

    product_id = [f"P{i:03d}" for i in range(1, len(product_Name) + 1)]

    Availability = []
    for i in product_Name:
        Availability.append("Available")

    while len(product_rating) < len(product_Name):
        product_rating.append("NA")

    while len(product_price) < len(product_Name):
        product_price.append("NA")

    while len(Product_Discount) < len(product_Name):
        Product_Discount.append("NA")

    mobiles_Details = {
        "product_id": product_id,
        "product_name": product_Name,
        "product_category": category,
        "product_price": product_price,
        "product_Discount": Product_Discount,
        "product_rating": product_rating,
        "product_url": product_urls,
        "product_Availability": Availability
    }

    df = p.DataFrame(mobiles_Details)
    df.to_csv("raw_products.csv", index=False)
    print("raw_products.csv created successfully!")
    return df


if __name__ == "__main__":
    scrape_products()
