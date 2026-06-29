import pandas as pd
import sqlite3

def load_data_to_sqlite(db_path="olist.db"):
    conn = sqlite3.connect(db_path)

    orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
    reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")
    products = pd.read_csv("data/raw/olist_products_dataset.csv")
    customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
    sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")
    payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
    items = pd.read_csv("data/raw/olist_order_items_dataset.csv")

    orders.to_sql("orders", conn, if_exists="replace", index=False)
    reviews.to_sql("order_reviews", conn, if_exists="replace", index=False)
    products.to_sql("products", conn, if_exists="replace", index=False)
    customers.to_sql("customers", conn, if_exists="replace", index=False)
    sellers.to_sql("sellers", conn, if_exists="replace", index=False)
    payments.to_sql("payments", conn, if_exists="replace", index=False)
    items.to_sql("order_items", conn, if_exists="replace", index=False)

    conn.close()