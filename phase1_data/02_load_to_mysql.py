# 02_load_to_mysql.py
import sys
import os
import pandas as pd
from sqlalchemy import create_engine, text

# 1. Dynamically find the root directory (2 levels up from this script)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))

# 2. Add root to path so Python can find config.py
sys.path.append(ROOT_DIR)
import config

# Create the engine using the root config file credentials
engine = create_engine(
    f"mysql+pymysql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}/{config.DB_NAME}"
)

# --- Olist tables ---
OLIST_FILES = {
    "olist_orders":           "olist_orders_dataset.csv",
    "olist_order_items":      "olist_order_items_dataset.csv",
    "olist_order_payments":   "olist_order_payments_dataset.csv",
    "olist_customers":        "olist_customers_dataset.csv",
    "olist_products":         "olist_products_dataset.csv",
    "olist_sellers":          "olist_sellers_dataset.csv",
    "olist_order_reviews":    "olist_order_reviews_dataset.csv",
}

def load_olist():
    for table_name, filename in OLIST_FILES.items():
        # Using ROOT_DIR ensures data is found even if terminal is inside phase_1
        filepath = os.path.join(ROOT_DIR, "data", "olist", filename)
        if not os.path.exists(filepath):
            print(f"✗ Missing: {filepath}")
            continue
        df = pd.read_csv(filepath)
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"✓ Loaded {table_name}: {len(df):,} rows")

# --- AdventureWorks tables ---
# In 02_load_to_mysql.py — replace your AW_FILES dict and load_adventureworks() with this

AW_FILES = {
    "aw_customers":             "adventureworks_customers.csv",
    "aw_products":              "adventureworks_products.csv",
    "aw_returns":               "adventureworks_returns.csv",
    "aw_sales_2015":            "adventureworks_sales_2015.csv",
    "aw_sales_2016":            "adventureworks_sales_2016.csv",
    "aw_sales_2017":            "adventureworks_sales_2017.csv",
    "aw_territories":           "adventureworks_territories.csv",
    "aw_calendar":              "adventureworks_calendar.csv",
    "aw_product_categories":    "adventureworks_product_categories.csv",
    "aw_product_subcategories": "adventureworks_product_subcategories.csv",
}

def load_adventureworks():
    for table_name, filename in AW_FILES.items():
        filepath = f"./data/adventureworks/{filename}"
        if not os.path.exists(filepath):
            print(f"✗ Missing: {filepath}")
            continue
        df = pd.read_csv(filepath, encoding='latin-1')
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"✓ Loaded {table_name}: {len(df):,} rows")

if __name__ == "__main__":
    load_olist()
    load_adventureworks()
