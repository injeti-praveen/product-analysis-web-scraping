<div align="center">

# 🛍️ Product Analysis and Web Scraping

**An end-to-end product analytics workflow: scrape, clean, analyse, visualise and store**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)

</div>

---

## 📌 Overview

This project collects product data from the web and turns it into business insight. It covers the full analytics workflow in Python, from scraping to cleaning to exploratory analysis, and loads the processed data into **SQL Server** for structured storage and querying.

<!-- Add the website/category you scraped, e.g. "Data was scraped from <site name>" -->

## 🔄 Workflow

```
Web pages ─► Requests + BeautifulSoup ─► Pandas / NumPy (clean + transform)
         ─► EDA + charts (Matplotlib, Plotly) ─► SQL Server
```

1. **Scrape** product pages with `Requests` and `BeautifulSoup`
2. **Clean and transform** with `Pandas` and `NumPy`
3. **Analyse** price, ratings, discounts, categories, reviews and **estimated revenue**
4. **Visualise** with `Matplotlib` and `Plotly`
5. **Store** the processed data in **SQL Server**

## 📊 Analysis and Visuals

- Price by category
- Rating distribution
- Price vs rating

<!-- Add chart screenshots to /images, then these will display -->
![Price by category](images/price_by_category.png)
![Rating distribution](images/rating_distribution.png)
![Price vs rating](images/price_vs_rating.png)

## 🔍 Key Insights

<!-- Add 3 to 5 real findings from your analysis, for example:
- Which category has the highest average price
- Whether higher price relates to higher ratings
- Which products or categories drive the most estimated revenue -->

## 🛠️ Tech Stack

`Python` · `Requests` · `BeautifulSoup` · `Pandas` · `NumPy` · `Matplotlib` · `Plotly` · `SQL Server`

## 📁 Repository Structure

```
product-analysis-web-scraping/
├── notebooks/        (Jupyter notebook: scraping, cleaning, EDA)
├── data/             (raw and cleaned CSV)
├── sql/              (table creation and queries)
├── images/           (chart screenshots)
├── requirements.txt
└── README.md
```

## 🚀 How to Run

```bash
pip install requests beautifulsoup4 pandas numpy matplotlib plotly
jupyter notebook
```

Run the notebook top to bottom, then load the cleaned data into SQL Server using the scripts in `sql/`.

## 👤 Author

**Praveen Kumar Injeti** · [LinkedIn](https://www.linkedin.com/in/injeti-praveen-3731bb2b2) · [GitHub](https://github.com/injeti-praveen) · praveeninjeti927@gmail.com
