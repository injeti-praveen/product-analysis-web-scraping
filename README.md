# PRODUCT INSIGHTS THROUGH WEB SCRAPING, ANALYSIS, AND DATABASE INTEGRATION

## Files

- `scraper.py` - collects product data from Smartprix and creates `raw_products.csv`.
- `processor.py` - cleans and processes the raw CSV and creates `clean_products.csv`.
- `analyzer.py` - performs analysis, collects product review counts, creates charts, and creates `analysis_summary.txt`.
- `db_handler.py` - creates/uses SQL Server `ProductDB`, creates the `Products` table, and inserts the first 5 products.
- `main.py` - runs all four steps in sequence.

## Required Python packages

```text
requests
beautifulsoup4
pandas
numpy
matplotlib
plotly
pyodbc
```

Install them with:

```bash
pip install requests beautifulsoup4 pandas numpy matplotlib plotly pyodbc
```

## How to execute

Open Command Prompt/Anaconda Prompt in this folder and run:

```bash
python main.py
```

The sequence is:

1. `scraper.py`
2. `processor.py`
3. `analyzer.py`
4. `db_handler.py`

## Output files

The scripts create:

- `raw_products.csv`
- `clean_products.csv`
- `analysis_summary.txt`
- `average_price_per_category.png`
- `product_ratings_histogram.png`
- `price_vs_rating.html`

## SQL Server

`db_handler.py` uses the SQL Server instance from the notebook:

```text
HP\SQLEXPRESS
```

It creates/uses the database:

```text
ProductDB
```

and the table:

```text
Products
```

If your SQL Server instance has a different name, change the `Server=` value in `db_handler.py`.

## ProductDB backup

The actual SQL Server `.bak` backup must be created from the SQL Server installation on the computer where `ProductDB` exists. In SQL Server Management Studio:

1. Right-click `ProductDB`.
2. Select `Tasks` -> `Back Up...`.
3. Select backup type `Full`.
4. Choose a destination ending in `ProductDB.bak`.
5. Create the backup and include the resulting `.bak` file with the submission.
