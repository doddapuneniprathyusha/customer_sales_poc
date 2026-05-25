from config.db_config import get_db_connection

def load_data(customers, products, sales, stores):

    print("✅ Loading data into database...")

    engine = get_db_connection()

    # Load into OLTP tables
    customers.to_sql("Customer", engine, if_exists="replace", index=False)
    products.to_sql("Product", engine, if_exists="replace", index=False)
    sales.to_sql("Sales", engine, if_exists="replace", index=False)
    stores.to_sql("Stores", engine, if_exists="replace", index=False)

    print("✅ Data Loaded Successfully!")
