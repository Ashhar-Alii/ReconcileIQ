# phase3_ai/05_ai_suggestions.py
import pandas as pd
from utils import get_engine, log
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import config

def generate_suggestions():
    engine = get_engine()

    df = pd.read_sql("SELECT * FROM data_quality_issues", engine)
    log(f"Generating suggestions for {len(df):,} issues", "INFO")

    suggestions = []

    for _, row in df.iterrows():
        issue_type = row.get("issue_type", "")
        severity   = row.get("severity", "")
        conf       = row.get("confidence_pct", 0)

        if issue_type == "DUPLICATE_CUSTOMER_ID":
            suggestion = (
                f"Merge duplicate customer records into single canonical ID. "
                f"Confidence: {conf}%."
            )
            action = "MERGE_RECORDS"

        elif issue_type == "AMOUNT_MISMATCH":
            diff = row.get("difference", 0) or 0
            if abs(diff) < 10:
                suggestion = (
                    f"Difference of ₹{abs(diff):.2f} likely a rounding error — "
                    f"auto-reconcile if within ₹10 tolerance."
                )
                action = "AUTO_RECONCILE"
            else:
                suggestion = (
                    f"Manual review required — ₹{abs(diff):,.2f} discrepancy "
                    f"between Sales and Finance. Request invoice copy from both teams."
                )
                action = "MANUAL_REVIEW"

        elif issue_type == "MISSING_IN_FINANCE":
            suggestion = (
                f"Order exists in Sales but not Finance — check if payment "
                f"was processed offline or if Finance sync failed. "
                f"Re-trigger sync for order batch."
            )
            action = "SYNC_REQUIRED"

        elif issue_type == "GHOST_ORDER":
            suggestion = (
                f"Payment and dispatch exist without a Sales record — "
                f"likely a data deletion or import error. "
                f"Restore from backup or create Sales record manually."
            )
            action = "DATA_RESTORATION"

        elif issue_type == "DISPATCHED_NOT_PAID":
            suggestion = (
                f"Revenue leakage risk — goods dispatched but no payment recorded. "
                f"Urgently contact Finance to locate payment or raise collection notice."
            )
            action = "URGENT_COLLECTION"

        elif issue_type == "ANOMALY_AMOUNT":
            suggestion = (
                f"Transaction amount is statistically unusual — verify this is "
                f"a legitimate bulk order and not a data entry error or fraud attempt."
            )
            action = "FRAUD_REVIEW"

        else:
            suggestion = "Review manually — no automated suggestion available."
            action = "MANUAL_REVIEW"

        suggestions.append({
            "issue_id":   row["issue_id"],
            "suggestion": suggestion,
            "action_code": action
        })

    df_sug = pd.DataFrame(suggestions)

    # Write suggestion columns to MySQL
    with engine.connect() as conn:
        from sqlalchemy import text

        for col_name, col_type in [("suggestion", "TEXT"), ("action_code", "VARCHAR(30)")]:
            result = conn.execute(text("""
                SELECT COUNT(*) FROM information_schema.COLUMNS
                WHERE TABLE_SCHEMA = :db
                AND TABLE_NAME    = 'data_quality_issues'
                AND COLUMN_NAME   = :col
            """), {"db": config.DB_NAME, "col": col_name})

            if result.scalar() == 0:
                conn.execute(text(f"""
                    ALTER TABLE data_quality_issues
                    ADD COLUMN {col_name} {col_type}
                """))
                conn.commit()
                log(f"Added column: {col_name}", "OK")
            else:
                log(f"Column already exists: {col_name}", "INFO")

    with engine.connect() as conn:
        from sqlalchemy import text
        for _, row in df_sug.iterrows():
            conn.execute(text("""
                UPDATE data_quality_issues
                SET suggestion  = :sug,
                    action_code = :act
                WHERE issue_id  = :id
            """), {
                "sug": row["suggestion"],
                "act": row["action_code"],
                "id":  int(row["issue_id"])
            })
        conn.commit()

    log("Suggestions written to data_quality_issues", "OK")

    print("\nAction code breakdown:")
    print(df_sug["action_code"].value_counts().to_string())
    return df_sug


if __name__ == "__main__":
    generate_suggestions()