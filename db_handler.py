import pyodbc as py


def create_database_and_insert(dd):
    dc = py.connect(
        "Driver={ODBC Driver 18 for SQL Server};"
        "Server=HP\\SQLEXPRESS;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;",
        autocommit=True
    )
    cursor = dc.cursor()

    cursor.execute("""
    IF NOT EXISTS (
        SELECT name
        FROM sys.databases
        WHERE name = 'ProductDB'
    )
    BEGIN
        CREATE DATABASE ProductDB
    END
    """)

    cursor.execute("USE ProductDB")

    cursor.execute('''
    IF NOT EXISTS (
        SELECT *
        FROM sys.tables
        WHERE name = 'Products'
    )
    BEGIN
        CREATE TABLE Products (
            Product_id VARCHAR(10) PRIMARY KEY,
            Product_Name VARCHAR(100),
            Category VARCHAR(50),
            Price INT,
            Rating DECIMAL(3,2),
            Discount DECIMAL(5,2)
        )
    END
    ''')

    for _, row in dd.head(5).iterrows():
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM Products WHERE Product_id = ?)
            INSERT INTO Products
            (Product_id, Product_Name, Category, Price, Rating, Discount)
            VALUES (?, ?, ?, ?, ?, ?)
        """,
            str(row["product_id"]),
            str(row["product_id"]),
            row["product_name"],
            row["product_category"],
            int(row["product_price"]),
            float(row["product_rating"]),
            float(row["product_Discount"])
        )

    cursor.execute('''
        SELECT TOP 10
            Product_id,
            Product_Name,
            Category,
            Price,
            Rating,
            Discount
        FROM Products
    ''')

    for row in cursor.fetchall():
        print(row)

    print("5 records inserted successfully!")
    cursor.close()
    dc.close()
    print("Database connection closed successfully!")


if __name__ == "__main__":
    import pandas as p
    dd = p.read_csv("clean_products.csv")
    create_database_and_insert(dd)
