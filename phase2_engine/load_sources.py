# phase2_engine/01_load_sources.py
import pandas as pd
from utils import get_engine, log

def load_all():
    engine = get_engine()

    # --- From MySQL ---
    log("Loading reconciliation_sales from MySQL...")
    sales_db = pd.read_sql("SELECT * FROM reconciliation_sales", engine)
    log(f"Sales (MySQL): {len(sales_db):,} rows", "OK")

    log("Loading reconciliation_finance from MySQL...")
    finance_db = pd.read_sql("SELECT * FROM reconciliation_finance", engine)
    log(f"Finance (MySQL): {len(finance_db):,} rows", "OK")

    log("Loading reconciliation_warehouse from MySQL...")
    warehouse_db = pd.read_sql("SELECT * FROM reconciliation_warehouse", engine)
    log(f"Warehouse (MySQL): {len(warehouse_db):,} rows", "OK")

    # --- From Excel files ---
    log("Loading Sales.xlsx...")
    sales_xl = pd.read_excel("phase1_data/exports/Sales.xlsx")
    log(f"Sales (Excel): {len(sales_xl):,} rows", "OK")

    log("Loading Finance.xlsx...")
    finance_xl = pd.read_excel("phase1_data/exports/Finance.xlsx")
    log(f"Finance (Excel): {len(finance_xl):,} rows", "OK")

    log("Loading Warehouse.xlsx...")
    warehouse_xl = pd.read_excel("phase1_data/exports/Warehouse.xlsx")
    log(f"Warehouse (Excel): {len(warehouse_xl):,} rows", "OK")

    # --- Standardise column names to lowercase ---
    for df in [sales_db, finance_db, warehouse_db,
               sales_xl, finance_xl, warehouse_xl]:
        df.columns = df.columns.str.lower().str.strip()

    return {
        "sales_db":     sales_db,
        "finance_db":   finance_db,
        "warehouse_db": warehouse_db,
        "sales_xl":     sales_xl,
        "finance_xl":   finance_xl,
        "warehouse_xl": warehouse_xl,
    }

if __name__ == "__main__":
    data = load_all()
    print(f"\nAll sources loaded. Keys: {list(data.keys())}")