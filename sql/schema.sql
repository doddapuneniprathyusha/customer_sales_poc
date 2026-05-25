-- CUSTOMER TABLE
CREATE TABLE Customer (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT,
    City TEXT
);


-- PRODUCT TABLE

CREATE TABLE Product (
    ProductID INTEGER PRIMARY KEY,
    ProductName TEXT,
    Category TEXT,
    Price REAL
);


-- SALES TABLE (TRANSACTION)
CREATE TABLE Sales (
    SalesID INTEGER PRIMARY KEY,
    CustomerID INTEGER,
    ProductID INTEGER,
    Quantity INTEGER,
    FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID),
    FOREIGN KEY (ProductID) REFERENCES Product(ProductID)
);

-- STORES TABLE
CREATE TABLE Stores (
    StoreID INTEGER PRIMARY KEY,
    StoreName TEXT,
    City TEXT
);
