# phase2_engine/04_write_issues.py
import pandas as pd
from datetime import datetime
from utils import get_engine, log
from sqlalchemy import text
from load_sources import load_all
from exact_matching import find_missing_records
from value_comparison import compare_amounts

def create_issues_table(engine):
    ddl = """
    CREATE TABLE IF NOT EXISTS data_quality_issues (
        issue_id        INT AUTO_INCREMENT PRIMARY KEY,
        order_id        VARCHAR(100),
        issue_type      VARCHAR(50),
        source_system   VARCHAR(50),
        target_system   VARCHAR(50),
        sales_amount    DECIMAL(15,2),
        finance_amount  DECIMAL(15,2),
        difference      DECIMAL(15,2),
        pct_difference  DECIMAL(8,2),
        description     TEXT,
        severity        VARCHAR(20),
        confidence_pct  INT,
        phase           VARCHAR(20) DEFAULT 'Phase2',
        detected_at     DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """
    with engine.connect() as conn:
        conn.execute(text(ddl))
        conn.commit()
    log("data_quality_issues table ready", "OK")

def run_phase2():
    engine = get_engine()
    create_issues_table(engine)

    print("\n── Loading sources ──")
    data = load_all()

    print("\n── Running exact matching ──")
    missing_df = find_missing_records(data)

    print("\n── Running value comparison ──")
    mismatch_df = compare_amounts(data)

    # Combine all Phase 2 issues
    all_issues = pd.concat([missing_df, mismatch_df], ignore_index=True)
    all_issues["phase"] = "Phase2"
    all_issues["detected_at"] = datetime.now()

    # Write to MySQL
    all_issues.to_sql(
        "data_quality_issues",
        engine,
        if_exists="append",   # append so Phase 3 AI issues can add to same table
        index=False
    )

    log(f"Wrote {len(all_issues):,} issues to data_quality_issues", "OK")

    # Print summary
    print("\n── Phase 2 Summary ──")
    print(all_issues.groupby(["issue_type","severity"])
                    .size()
                    .reset_index(name="count")
                    .to_string(index=False))

if __name__ == "__main__":
    run_phase2()