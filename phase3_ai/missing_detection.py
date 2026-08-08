# phase3_ai/03_missing_detection.py
import pandas as pd
from utils import get_engine, log

def find_orphan_records():
    engine = get_engine()

    sales     = pd.read_sql("SELECT order_id, total_amount, order_date FROM reconciliation_sales", engine)
    finance   = pd.read_sql("SELECT order_id, total_amount FROM reconciliation_finance", engine)
    warehouse = pd.read_sql("SELECT order_id FROM reconciliation_warehouse", engine)

    sales_ids     = set(sales["order_id"])
    finance_ids   = set(finance["order_id"])
    warehouse_ids = set(warehouse["order_id"])

    issues = []

    # Pattern 1: In Finance AND Warehouse but NOT in Sales
    # (Payment received, goods dispatched — but no sales record)
    ghost_orders = (finance_ids & warehouse_ids) - sales_ids
    log(f"Ghost orders (Finance+Warehouse, missing Sales): {len(ghost_orders):,}", "WARN")
    for oid in ghost_orders:
        issues.append({
            "order_id":       oid,
            "issue_type":     "GHOST_ORDER",
            "source_system":  "Finance+Warehouse",
            "target_system":  "Sales",
            "description":    (
                f"Order {oid} has payment and dispatch records "
                f"but no sales entry — possible unrecorded sale or data deletion"
            ),
            "severity":       "CRITICAL",
            "confidence_pct": 100,
            "phase":          "Phase3"
        })

    # Pattern 2: In Sales only (no payment, no dispatch)
    sales_only = sales_ids - finance_ids - warehouse_ids
    log(f"Sales-only orders (no payment, no dispatch): {len(sales_only):,}", "WARN")
    for oid in list(sales_only)[:500]:  # cap at 500 to avoid overloading
        row = sales[sales["order_id"] == oid].iloc[0]
        issues.append({
            "order_id":       oid,
            "issue_type":     "UNPROCESSED_ORDER",
            "source_system":  "Sales",
            "target_system":  "Finance+Warehouse",
            "sales_amount":   row["total_amount"],
            "description":    (
                f"Order {oid} (₹{row['total_amount']:,.2f}) exists only in Sales — "
                f"no payment received and no dispatch recorded"
            ),
            "severity":       "HIGH",
            "confidence_pct": 100,
            "phase":          "Phase3"
        })

    # Pattern 3: Dispatched but no payment collected
    dispatched_no_payment = warehouse_ids - finance_ids
    log(f"Dispatched without payment: {len(dispatched_no_payment):,}", "WARN")
    for oid in list(dispatched_no_payment)[:300]:
        issues.append({
            "order_id":       oid,
            "issue_type":     "DISPATCHED_NOT_PAID",
            "source_system":  "Warehouse",
            "target_system":  "Finance",
            "description":    (
                f"Order {oid} was dispatched by Warehouse "
                f"but Finance has no payment record — possible revenue leakage"
            ),
            "severity":       "CRITICAL",
            "confidence_pct": 100,
            "phase":          "Phase3"
        })

    df_issues = pd.DataFrame(issues)
    log(f"Orphan record issues: {len(df_issues):,}", "OK")
    return df_issues


if __name__ == "__main__":
    df = find_orphan_records()
    print(df.groupby(["issue_type", "severity"]).size())