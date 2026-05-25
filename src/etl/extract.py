import pandas as pd
import os

def extract():
    print("✅ Extracting data...")

    base_path = os.path.join(os.path.dirname(__file__), "../../data")

    customers = pd.read_csv(os.path.join(base_path, "customers.csv"))
    products = pd.read_csv(os.path.join(base_path, "products.csv"))
    sales = pd.read_csv(os.path.join(base_path, "sales.csv"))
    stores = pd.read_csv(os.path.join(base_path, "stores.csv"))

    print("✅ Data Extracted")

    return customers, products, sales, stores