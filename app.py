from flask import Flask, jsonify, request
from sqlalchemy import create_engine, text
import pandas as pd

# ✅ Create app
app = Flask(__name__)

# ✅ DB connection
engine = create_engine("sqlite:///./customer_sales.db")

# ✅ HOME (prevents 404 on root)
@app.route('/')
def home():
    return "API is running ✅"

# ✅ GET Customers
@app.route('/customer', methods=['GET'])
def get_customers():
    df = pd.read_sql("SELECT * FROM Customer", engine)
    return jsonify(df.to_dict(orient="records"))

# ✅ GET Products
@app.route('/product', methods=['GET'])
def get_products():
    df = pd.read_sql("SELECT * FROM Product", engine)
    return jsonify(df.to_dict(orient="records"))

# ✅ GET Sales
@app.route('/sales', methods=['GET'])
def get_sales():
    df = pd.read_sql("SELECT * FROM Sales", engine)
    return jsonify(df.to_dict(orient="records"))

# ✅ GET Sales Details (JOIN)
@app.route('/sales-details-alt', methods=['GET'])
def sales_details_alt():

    # Read tables
    customers = pd.read_sql("SELECT * FROM Customer", engine)
    products = pd.read_sql("SELECT * FROM Product", engine)
    sales = pd.read_sql("SELECT * FROM Sales", engine)

    # Merge Sales + Customer
    df = pd.merge(sales, customers, on="CustomerID")

    # Merge above with Product
    df = pd.merge(df, products, on="ProductID")

    # Calculate total
    df["Total"] = df["Quantity"] * df["Price"]

    # Select required columns
    result = df[["Name", "ProductName", "Quantity", "Price", "Total"]]

    return jsonify(result.to_dict(orient="records"))

# ✅ POST - Add Customer
@app.route('/add-customer', methods=['POST'])
def add_customer():
    data = request.json

    df = pd.DataFrame([data])
    df.to_sql("Customer", engine, if_exists="append", index=False)

    return jsonify({"message": "Customer added successfully"})

#POST - Add product
@app.route('/add-product', methods=['POST'])
def add_product():
    data = request.get_json()

    df = pd.DataFrame([data])
    df.to_sql("Product", engine, if_exists="append", index=False)

    return jsonify({"message": "Product added successfully"})

#POST - Add sales
@app.route('/add-sales', methods=['POST'])
def add_sales():
    data = request.get_json()

    df = pd.DataFrame([data])
    df.to_sql("Sales", engine, if_exists="append", index=False)

    return jsonify({"message": "Sales record added successfully"})

# ✅ Run app (MUST be at END)
if __name__ == '__main__':
    app.run(debug=True) 
