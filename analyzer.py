import re
import requests
from bs4 import BeautifulSoup
import pandas as p
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36",
    "Referer": "https://www.getmyuni.com/all-colleges"
}


def analyze_products(dd):
    product_urls = dd["product_url"].tolist()

    Number_of_Reviews = []
    for url in product_urls:
        if url.startswith("/"):
            url = "https://www.smartprix.com" + url
        try:
            response = requests.get(url, headers=headers, timeout=10)
            product_html = BeautifulSoup(response.text, "html.parser")
            text = product_html.get_text(" ", strip=True)
            position = text.find("User Reviews")
            if position != -1:
                review_section = text[position:position + 300]
                match = re.search(r'(\d[\d,]*)\s+ratings?', review_section, re.IGNORECASE)
                if match:
                    review_count = int(match.group(1).replace(",", ""))
                else:
                    review_count = 0
            else:
                review_count = 0
        except Exception as e:
            print("Error:", e)
            review_count = 0
        Number_of_Reviews.append(review_count)

    dd["Number_of_Reviews"] = Number_of_Reviews
    dd["final_price"] = dd["Discounted_Prices"]
    dd["total_estimated_revenue"] = dd["final_price"] * dd["Number_of_Reviews"]

    dd["average_score"] = (
        dd["product_rating"] + (dd["product_Discount"] / 10)
    ) / 2

    Category_Summary = dd.groupby("product_category").agg(
        total_products=("product_id", "count"),
        average_price=("product_price", "mean"),
        median_rating=("product_rating", "median"),
        estimated_revenue=("total_estimated_revenue", "sum")
    )
    Category_Summary["average_price"] = Category_Summary["average_price"].round(2)
    Category_Summary["median_rating"] = Category_Summary["median_rating"].round(2)
    Category_Summary["estimated_revenue"] = Category_Summary["estimated_revenue"].round(2)

    def classify_performence(rating):
        if rating >= 4.5:
            return "Excellent"
        elif rating >= 4.0:
            return "Good"
        elif rating >= 3.0:
            return "Average"
        else:
            return "Poor"

    df = p.read_csv("raw_products.csv")
    df["product_rating"] = p.to_numeric(df["product_rating"], errors="coerce")
    dd["Performance"] = df["product_rating"].apply(classify_performence)

    missing_values = dd.isnull().sum()
    print(missing_values)

    average_price = dd.groupby("product_category")["product_price"].mean()
    plt.figure(figsize=(8, 5), dpi=200)
    average_price.plot(kind="bar", color="grey")
    plt.title("Average Price Per Category")
    plt.xlabel("product_category")
    plt.ylabel("product_price")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("average_price_per_category.png")
    plt.close()

    plt.figure(figsize=(8, 5), dpi=200)
    plt.hist(dd["product_rating"], color="Brown")
    plt.title("Distribution of Product Ratings")
    plt.xlabel("product_rating")
    plt.ylabel("Number of Products")
    plt.tight_layout()
    plt.savefig("product_ratings_histogram.png")
    plt.close()

    fig = px.scatter(
        dd,
        x="product_price",
        y="product_rating",
        hover_name="product_name",
        color="product_category",
        title="Price vs Rating",
        labels={
            "product_price": "Price (₹)",
            "product_rating": "Product Rating"
        }
    )
    fig.write_html("price_vs_rating.html")

    product_category_summary = dd.groupby("product_category").agg(
        total_products=("product_id", "count"),
        average_price=("product_price", "mean"),
        median_rating=("product_rating", "median"),
        estimated_revenue=("total_estimated_revenue", "sum")
    )

    summary_text = f"""PRODUCT INSIGHTS - ANALYSIS SUMMARY
========================================
Total products analyzed: {len(dd)}
Overall average price: Rs. {dd['product_price'].mean():.2f}
Overall average rating: {dd['product_rating'].mean():.2f}
Overall average discount: {dd['product_Discount'].mean():.2f}%
Total estimated revenue (all products): Rs. {dd['total_estimated_revenue'].sum():,.2f}

Category breakdown:
"""

    for product_category, row in product_category_summary.iterrows():
        summary_text += (
            f"  - {product_category}: {int(row['total_products'])} products | "
            f"avg price Rs.{row['average_price']:.2f} | "
            f"median rating {row['median_rating']:.2f} | "
            f"est. revenue Rs.{row['estimated_revenue']:,.2f}\n"
        )

    top_category = product_category_summary["estimated_revenue"].idxmax()
    average_reviews = dd["Number_of_Reviews"].mean()
    hot_picks = dd[
        (dd["Performance"].isin(["Good", "Excellent"])) &
        (dd["Number_of_Reviews"] > average_reviews)
    ]

    summary_text += f"""
Top revenue-generating category: {top_category}
Hot-pick products (Good/Excellent rating + above-avg reviews): {len(hot_picks)}
"""

    with open("analysis_summary.txt", "w", encoding="utf-8") as file:
        file.write(summary_text)

    dd.to_csv("clean_products.csv", index=False)
    print("analysis_summary.txt created successfully!")
    print(summary_text)
    return dd


if __name__ == "__main__":
    dd = p.read_csv("clean_products.csv")
    analyze_products(dd)
