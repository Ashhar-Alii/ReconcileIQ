# phase3_ai/01_fuzzy_matching.py
import pandas as pd
from rapidfuzz import fuzz, process
from utils import get_engine, log

def find_duplicate_customers(threshold=85):
    engine = get_engine()

    df = pd.read_sql("SELECT * FROM reconciliation_customers", engine)
    log(f"Loaded {len(df):,} customer records", "OK")

    # Olist uses customer_unique_id — same person, different order IDs
    # Group by unique customer and find near-matches in names/zip
    unique = df.drop_duplicates(subset=["customer_unique_id"]).copy()
    unique["identifier"] = (
        unique["customer_city"].fillna("") + "_" +
        unique["customer_zip_code_prefix"].astype(str)
    )

    log(f"Unique customers: {len(unique):,}", "OK")
    log(f"Total records: {len(df):,} — difference = real duplicates", "WARN")

    issues = []

    # Find customers with same zip but multiple unique IDs
    zip_groups = df.groupby("customer_zip_code_prefix")

    for zip_code, group in zip_groups:
        unique_ids = group["customer_unique_id"].unique()
        if len(unique_ids) < 2:
            continue

        # Fuzzy match city names within same zip (catches typos)
        cities = group["customer_city"].unique().tolist()
        if len(cities) > 1:
            for i, city in enumerate(cities):
                matches = process.extract(
                    city,
                    cities[i+1:],
                    scorer=fuzz.token_sort_ratio,
                    score_cutoff=threshold
                )
                for match_city, score, _ in matches:
                    issues.append({
                        "order_id":       None,
                        "issue_type":     "DUPLICATE_CUSTOMER",
                        "source_system":  "Customers",
                        "target_system":  "Customers",
                        "description":    (
                            f"Possible duplicate: '{city}' and '{match_city}' "
                            f"in zip {zip_code} — similarity {score}%"
                        ),
                        "severity":       "MEDIUM" if score < 95 else "HIGH",
                        "confidence_pct": score,
                        "phase":          "Phase3"
                    })

    # Also flag customers with same unique_id appearing under different customer_ids
    dup_unique = df[df.duplicated(subset=["customer_unique_id"], keep=False)]
    real_dups = len(dup_unique["customer_unique_id"].unique())
    log(f"Customers with multiple IDs (real dupes): {real_dups:,}", "WARN")

    for uid, group in dup_unique.groupby("customer_unique_id"):
        if len(group) > 1:
            issues.append({
                "order_id":       None,
                "issue_type":     "DUPLICATE_CUSTOMER_ID",
                "source_system":  "Customers",
                "target_system":  "Customers",
                "description":    (
                    f"Customer unique_id '{uid}' appears under "
                    f"{len(group)} different customer_ids: "
                    f"{list(group['customer_id'])[:3]}..."
                ),
                "severity":       "HIGH",
                "confidence_pct": 100,
                "phase":          "Phase3"
            })

    df_issues = pd.DataFrame(issues)
    log(f"Fuzzy duplicate issues found: {len(df_issues):,}", "OK")
    return df_issues


if __name__ == "__main__":
    df = find_duplicate_customers()
    print(df[["issue_type", "severity", "confidence_pct"]].head(10))