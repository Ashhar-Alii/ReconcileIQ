# 04_export_excel.py
import pandas as pd
from sqlalchemy import create_engine
import os
import sys
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.append(ROOT_DIR)
import config

engine = create_engine(
    f"mysql+pymysql://{config.DB_USER}:{config.DB_PASSWORD}@{config.DB_HOST}/{config.DB_NAME}"
)

def export_all():
    tables = {
        "Sales.xlsx":     "SELECT * FROM reconciliation_sales",
        "Finance.xlsx":   "SELECT * FROM reconciliation_finance",
        "Warehouse.xlsx": "SELECT * FROM reconciliation_warehouse",
    }

    for filename, query in tables.items():
        df = pd.read_sql(query, engine)
        df.to_excel(f"./exports/{filename}", index=False)
        print(f"✓ Exported {filename}: {len(df):,} rows")

if __name__ == "__main__":
    import os
    os.makedirs("./exports", exist_ok=True)
    export_all()