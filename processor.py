import pandas as p
import math
import statistics
import numpy as np


def classify_price(Price):
    if Price < 30000:
        return "Low Price"
    elif Price <= 70000:
        return "Medium Price"
    elif Price <= 95000:
        return "High Price"
    else:
        return "Very High"


def classify_ratings(Rating):
    if Rating < 2:
        return "Poor"
    elif Rating < 3:
        return "Average"
    elif Rating < 4:
        return "Good"
    else:
        return "Excellent"


def calculated_discounted_prices(price, Discount):
    final_price = price - (price * Discount / 100)
    return final_price


def safe_numeric_conversion(value):
    value = str(value).replace("₹", "").replace(",", "").replace("%", "")
    return value


def calculated_summmary_statistics(value):
    try:
        values = [float(value) for value in value if value is not None]
        if len(values) == 0:
            return {"mean": 0, "standard_deviation": 0}
        mean_value = statistics.mean(values)
        standard_deviation = statistics.stdev(values) if len(values) > 1 else 0
        return {
            "mean_value": round(mean_value, 2),
            "standard_deviation": round(standard_deviation, 2)
        }
    except (TypeError, ValueError):
        return {"mean": 0, "standard_deviation": 0}


def process_products():
    dd = p.read_csv("raw_products.csv")

    dd["product_price"] = dd["product_price"].astype(str).str.replace("₹", " ", regex=False).str.replace(",", "", regex=False)
    dd["product_price"] = p.to_numeric(dd["product_price"], errors="coerce")

    dd["product_Discount"] = dd["product_Discount"].astype(str).str.replace("%", " ", regex=False)
    dd["product_Discount"] = p.to_numeric(dd["product_Discount"], errors="coerce")
    dd["product_Discount"] = dd["product_Discount"].fillna(0)

    dd["product_rating"] = p.to_numeric(dd["product_rating"], errors="coerce")
    dd["product_rating"] = dd["product_rating"].fillna(dd["product_rating"].mean())

    dd["product_name"] = dd["product_name"].str.lower()
    dd["product_name"] = dd["product_name"].str.strip()

    dd["product_category"] = dd["product_category"].str.replace("Vivo pro propro pro\t pro propro pro\t", "Vivo pro")
    dd["product_category"] = dd["product_category"].str.replace(
        r"Vivo pro propro pro\s*pro propro pro",
        "Vivo Pro",
        regex=True
    )

    tuple_products = [
        (
            row["product_id"],
            row["product_name"],
            row["product_category"],
            row["product_price"],
            row["product_Discount"],
            row["product_rating"]
        )
        for _, row in dd.iterrows()
    ]

    category_count = dd["product_category"].value_counts().to_dict()
    category_price = dd.groupby("product_category")["product_price"].sum()
    category_price_list = dd.groupby("product_category")["product_price"].apply(list).to_dict()

    dd["price_Band"] = dd["product_price"].apply(classify_price)
    dd["Ratings_Levels"] = dd["product_rating"].apply(classify_ratings)

    high_performers = dd[dd["price_Band"].isin(["High Price", "Medium Price"])]

    dd["Discounted_Prices"] = dd.apply(
        lambda row: calculated_discounted_prices(row["product_price"], row["product_Discount"]),
        axis=1
    )

    price_array = dd["product_price"].to_numpy()
    Rating_array = dd["product_rating"].to_numpy()
    price_min = np.min(price_array)
    price_max = np.max(price_array)
    price_normalized = (price_array - price_min) / (price_max - price_min)
    dd["normalized_price"] = price_normalized

    dd["final_price"] = dd["Discounted_Prices"]

    Top_Products_Rating = dd.loc[dd["product_rating"] >= 4.1, "product_name"].tolist()
    Top_Products_Price = [
        name
        for name, price in zip(dd["product_name"], dd["product_price"])
        if price > 45000
    ]

    filtered_products = [{
        "product_id": Product_id,
        "product_name": Product_Name,
        "product_rating": Rating,
        "product_Discount": Discount
    }
    for Product_id, Product_Name, Rating, Discount in zip(
        dd["product_id"], dd["product_name"], dd["product_rating"], dd["product_Discount"]
    )
    if Rating > 4 and Discount < 5]

    dd.to_csv("clean_products.csv", index=False)
    print("clean_products.csv created successfully!")
    return dd


if __name__ == "__main__":
    process_products()
