import pandas as pd
import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
import pandas as pd

from sqlalchemy import create_engine

def load_all_dfs():
  
    df_order_reviews = pd.read_csv("../data/raw/olist_order_reviews_dataset.csv")
    df_order = pd.read_csv("../data/raw/olist_orders_dataset.csv")
    df_customers = pd.read_csv("../data/raw/olist_customers_dataset.csv") 
    df_order_items = pd.read_csv("../data/raw/olist_order_items_dataset.csv")
    df_order_payments = pd.read_csv("../data/raw/olist_order_payments_dataset.csv")
    df_productsdf_sellers = pd.read_csv("../data/raw/olist_sellers_dataset.csv")
    df_products = pd.read_csv("../data/raw/olist_products_dataset.csv")
    df_geo_location = pd.read_csv("../data/raw/olist_geolocation_dataset.csv")
    df_product_category_name_translation = pd.read_csv("../data/raw/product_category_name_translation.csv")

    dfs = [df_order_reviews, df_order, df_customers, df_order_items, df_order_payments, df_products, df_geo_location, df_product_category_name_translation]

    dfs = {
    "df_order_reviews": df_order_reviews,
    "df_order": df_order,
    "df_customers": df_customers,
    "df_order_items": df_order_items,
    "df_order_payments": df_order_payments,
    "df_products": df_products,
    "df_geo_location": df_geo_location,
    "df_product_category_name_translation": df_product_category_name_translation
    }
    engine = create_engine("mssql+pyodbc://username:password@dsn_name")
    # The preprocessed datasets are now saved in the ../data/raw/preprocessed/ directory with cleaned names.
    for name, df in dfs.items():
     clean_name = name.replace("df_", "")  # remove prefix
     df.to_csv(f"../data/raw/preprocessed/{clean_name}.csv", index=False)
# move to db folder and run the following command to create the database and tables:
# python create_tables.py
    for name, df in dfs.items():
     table_name = name.removeprefix("df_")
     df.to_sql(table_name, con=engine, if_exists='replace', index=False)
     print(f"Saved {name} to database as {table_name}")
 
"""  return {
        "df_order_reviews": pd.read_csv(
            os.path.join(BASE_DIR,"data/raw/preprocessed/order_reviews.csv")),
        "df_order": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/order.csv")),
        "df_customers": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/customers.csv")),
        "df_order_items": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/order_items.csv")),
        "df_order_payments": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/order_payments.csv")),
        "df_products": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/products.csv")),
        "df_geo_location": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/geo_location.csv")),
        "df_product_category_name_translation": pd.read_csv(os.path.join(BASE_DIR,"data/raw/preprocessed/product_category_name_translation.csv"))
    }
"""