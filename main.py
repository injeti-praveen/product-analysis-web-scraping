import scraper
import processor
import analyzer
import db_handler


def main():
    print("1. Scraping raw product data...")
    scraper.scrape_products()

    print("2. Processing product data...")
    dd = processor.process_products()

    print("3. Analyzing products and creating charts/report...")
    dd = analyzer.analyze_products(dd)

    print("4. Loading products into SQL Server ProductDB...")
    db_handler.create_database_and_insert(dd)

    print("\nAll project steps completed.")


if __name__ == "__main__":
    main()
