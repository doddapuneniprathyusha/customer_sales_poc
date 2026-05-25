def transform_data(customers, products, sales, stores):

    print("🔄 Transforming data...")

    # Remove duplicates
    customers = customers.drop_duplicates()
    products = products.drop_duplicates()
    sales = sales.drop_duplicates()
    stores = stores.drop_duplicates()

    print("✅ Transformation Completed")

    return customers, products, sales, stores
