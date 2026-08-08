# phase3_ai/run_phase3.py
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils import get_engine, log
import pandas as pd
from datetime import datetime

def run_phase3():
    from fuzzy_matching     import find_duplicate_customers
    from anomaly_detection  import train_and_detect
    from missing_detection  import find_orphan_records
    from explanation_engine import generate_explanations
    from ai_suggestions     import generate_suggestions

    engine = get_engine()
    print("\n" + "="*50)
    print("  PHASE 3 — AI / ML LAYER")
    print("="*50)

    print("\n── Step 1: Fuzzy duplicate detection ──")
    fuzzy_df = find_duplicate_customers()

    print("\n── Step 2: Anomaly detection ──")
    anomaly_df = train_and_detect()

    print("\n── Step 3: Orphan record detection ──")
    orphan_df = find_orphan_records()

    # Combine all Phase 3 issues and write to MySQL
    all_issues = pd.concat([fuzzy_df, anomaly_df, orphan_df], ignore_index=True)
    all_issues["phase"] = "Phase3"
    all_issues["detected_at"] = datetime.now()

    all_issues.to_sql(
        "data_quality_issues",
        engine,
        if_exists="append",
        index=False
    )
    log(f"Wrote {len(all_issues):,} Phase 3 issues to MySQL", "OK")

    print("\n── Step 4: AI explanations ──")
    generate_explanations(sample_size=100)

    print("\n── Step 5: AI suggestions ──")
    generate_suggestions()

    # Final summary
    summary = pd.read_sql("""
        SELECT phase, issue_type, severity, COUNT(*) as count
        FROM data_quality_issues
        GROUP BY phase, issue_type, severity
        ORDER BY phase, count DESC
    """, engine)

    print("\n" + "="*50)
    print("  PHASE 3 COMPLETE — FULL ISSUE SUMMARY")
    print("="*50)
    print(summary.to_string(index=False))

if __name__ == "__main__":
    run_phase3()