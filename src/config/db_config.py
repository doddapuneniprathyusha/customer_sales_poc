from sqlalchemy import create_engine

def get_db_connection():
    # SQLite DB connection
    engine = create_engine("sqlite:///customer_sales.db")
    return engine