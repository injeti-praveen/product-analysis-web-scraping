IF DB_ID('ProductDB') IS NULL
BEGIN
    CREATE DATABASE ProductDB;
END;
GO

USE ProductDB;
GO

IF OBJECT_ID('dbo.Products', 'U') IS NULL
BEGIN
    CREATE TABLE Products (
        Product_id VARCHAR(10) PRIMARY KEY,
        Product_Name VARCHAR(100),
        Category VARCHAR(50),
        Price INT,
        Rating DECIMAL(3,2),
        Discount DECIMAL(5,2)
    );
END;
GO

-- The notebook inserted the first five products into Products.
