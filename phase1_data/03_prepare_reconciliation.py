# 03_prepare_reconciliation.py
import pandas as pd
from sqlalchemy import create_engine
import sys
import os


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.append(ROOT_DIR)
import config

engine = create_engine(
    f"mysql+pymysql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}/{config.DB_NAME}"
)

def build_sales_view():
    """
    Sales view: built from Olist orders + order_items
    Represents what the Sales team recorded
    """
    query = """
        SELECT
            o.order_id,
            o.customer_id,
            o.order_purchase_timestamp  AS order_date,
            o.order_status              AS status,
            SUM(oi.price + oi.freight_value) AS total_amount,
            COUNT(oi.order_item_id)     AS item_count
        FROM olist_orders o
        JOIN olist_order_items oi ON o.order_id = oi.order_id
        WHERE o.order_status IN ('delivered', 'shipped', 'invoiced')
        GROUP BY o.order_id, o.customer_id, 
                 o.order_purchase_timestamp, o.order_status
    """
    df = pd.read_sql(query, engine)
    df.to_sql('reconciliation_sales', engine, if_exists='replace', index=False)
    print(f"✓ Sales view: {len(df):,} records")
    return df

def build_finance_view():
    """
    Finance view: built from Olist payments
    Represents what Finance actually recorded as received
    REAL discrepancies exist here — payment amounts vs item amounts don't always match
    """
    query = """
        SELECT
            op.order_id,
            SUM(op.payment_value)       AS total_amount,
            COUNT(op.payment_sequential) AS payment_count,
            GROUP_CONCAT(DISTINCT op.payment_type) AS payment_methods
        FROM olist_order_payments op
        GROUP BY op.order_id
    """
    df = pd.read_sql(query, engine)
    df.to_sql('reconciliation_finance', engine, if_exists='replace', index=False)
    print(f"✓ Finance view: {len(df):,} records")
    return df

def build_warehouse_view():
    """
    Warehouse view: from order_items — what was physically dispatched
    """
    query = """
        SELECT
            oi.order_id,
            oi.product_id,
            oi.seller_id,
            COUNT(oi.order_item_id)  AS units_dispatched,
            SUM(oi.price)            AS goods_value,
            o.order_delivered_customer_date AS delivery_date
        FROM olist_order_items oi
        JOIN olist_orders o ON oi.order_id = o.order_id
        GROUP BY oi.order_id, oi.product_id, oi.seller_id,
                 o.order_delivered_customer_date
    """
    df = pd.read_sql(query, engine)
    df.to_sql('reconciliation_warehouse', engine, if_exists='replace', index=False)
    print(f"✓ Warehouse view: {len(df):,} records")
    return df

def build_customer_master():
    """
    Customer master: for fuzzy matching in Phase 3
    Olist has customer_unique_id which catches real duplicates
    """
    query = """
        SELECT
            customer_id,
            customer_unique_id,
            customer_city,
            customer_state,
            customer_zip_code_prefix
        FROM olist_customers
    """
    df = pd.read_sql(query, engine)
    df.to_sql('reconciliation_customers', engine, if_exists='replace', index=False)
    print(f"✓ Customer master: {len(df):,} records")
    print(f"  Unique customers: {df['customer_unique_id'].nunique():,}")
    print(f"  Duplicate IDs (real!): {len(df) - df['customer_unique_id'].nunique():,}")

if __name__ == "__main__":
    build_sales_view()
    build_finance_view()
    build_warehouse_view()
    build_customer_master()