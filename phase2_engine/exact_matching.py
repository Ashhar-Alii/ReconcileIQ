# phase2_engine/02_exact_matching.py
import pandas as pd
from utils import log

def find_missing_records(data):
    issues = []

    sales    = data["sales_db"]
    finance  = data["finance_db"]
    warehouse= data["warehouse_db"]

    sales_ids     = set(sales["order_id"])
    finance_ids   = set(finance["order_id"])
    warehouse_ids = set(warehouse["order_id"])

    # Orders in Sales but NOT in Finance
    in_sales_not_finance = sales_ids - finance_ids
    log(f"Orders in Sales, missing in Finance: {len(in_sales_not_finance):,}", "WARN")
    for oid in in_sales_not_finance:
        issues.append({
            "order_id":       oid,
            "issue_type":     "MISSING_IN_FINANCE",
            "source_system":  "Sales",
            "target_system":  "Finance",
            "description":    f"Order {oid} exists in Sales but not in Finance — possible sync delay or dropped record",
            "severity":       "HIGH",
            "confidence_pct": 100,
        })

    # Orders in Finance but NOT in Sales
    in_finance_not_sales = finance_ids - sales_ids
    log(f"Orders in Finance, missing in Sales: {len(in_finance_not_sales):,}", "WARN")
    for oid in in_finance_not_sales:
        issues.append({
            "order_id":       oid,
            "issue_type":     "MISSING_IN_SALES",
            "source_system":  "Finance",
            "target_system":  "Sales",
            "description":    f"Order {oid} recorded in Finance but not in Sales — payment received for unknown order",
            "severity":       "CRITICAL",
            "confidence_pct": 100,
        })

    # Orders in Sales but NOT in Warehouse
    in_sales_not_warehouse = sales_ids - warehouse_ids
    log(f"Orders sold but not dispatched (Warehouse gap): {len(in_sales_not_warehouse):,}", "WARN")
    for oid in in_sales_not_warehouse:
        issues.append({
            "order_id":       oid,
            "issue_type":     "MISSING_IN_WAREHOUSE",
            "source_system":  "Sales",
            "target_system":  "Warehouse",
            "description":    f"Order {oid} in Sales but no dispatch record in Warehouse",
            "severity":       "MEDIUM",
            "confidence_pct": 100,
        })

    log(f"Total missing record issues: {len(issues):,}", "OK")
    return pd.DataFrame(issues)

if __name__ == "__main__":
    from load_sources import load_all
    data = load_all()
    df = find_missing_records(data)
    print(df.head())