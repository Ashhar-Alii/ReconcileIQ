# phase2_engine/03_value_comparison.py
import pandas as pd
from utils import log

def compare_amounts(data):
    issues = []

    sales   = data["sales_db"][["order_id", "total_amount"]].copy()
    finance = data["finance_db"][["order_id", "total_amount"]].copy()

    # Inner join — only orders present in BOTH systems
    merged = sales.merge(finance, on="order_id", suffixes=("_sales", "_finance"))

    # Calculate difference
    merged["difference"]   = (merged["total_amount_finance"] - merged["total_amount_sales"]).round(2)
    merged["abs_diff"]     = merged["difference"].abs()
    merged["pct_diff"]     = ((merged["abs_diff"] / merged["total_amount_sales"]) * 100).round(2)

    # Flag mismatches — even ₹0.01 difference matters in reconciliation
    mismatches = merged[merged["abs_diff"] > 0].copy()
    log(f"Amount mismatches found: {len(mismatches):,}", "WARN")
    log(f"Clean matching records:  {len(merged) - len(mismatches):,}", "OK")

    for _, row in mismatches.iterrows():
        severity = "LOW"
        if row["abs_diff"] > 1000:   severity = "MEDIUM"
        if row["abs_diff"] > 10000:  severity = "HIGH"
        if row["abs_diff"] > 100000: severity = "CRITICAL"

        issues.append({
            "order_id":         row["order_id"],
            "issue_type":       "AMOUNT_MISMATCH",
            "source_system":    "Sales",
            "target_system":    "Finance",
            "sales_amount":     row["total_amount_sales"],
            "finance_amount":   row["total_amount_finance"],
            "difference":       row["difference"],
            "pct_difference":   row["pct_diff"],
            "description":      (
                f"Order {row['order_id']}: Sales=₹{row['total_amount_sales']:,.2f}, "
                f"Finance=₹{row['total_amount_finance']:,.2f}, "
                f"Diff=₹{row['difference']:,.2f} ({row['pct_diff']}%)"
            ),
            "severity":         severity,
            "confidence_pct":   99,
        })

    return pd.DataFrame(issues)

if __name__ == "__main__":
    from load_sources import load_all
    data = load_all()
    df = compare_amounts(data)
    print(f"\nSample mismatches:\n{df[['order_id','difference','severity']].head(10)}")