import pandas as pd
import anthropic
from utils import get_engine, log
import time
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import config
from groq import Groq

client = Groq(api_key=config.GROQ_API_KEY)  # reads GROQAPI_KEY from env

SYSTEM_PROMPT = """You are a data quality analyst. Given a data reconciliation issue, 
write a concise 2-sentence plain-English explanation suitable for a business executive.
First sentence: what the problem is. Second sentence: what likely caused it and what action to take.
Be specific with numbers when provided. No technical jargon."""

def explain_issue(issue: dict) -> str:
    prompt = f"""Issue Type: {issue.get('issue_type')}
Order ID: {issue.get('order_id')}
Source System: {issue.get('source_system')}
Target System: {issue.get('target_system')}
Sales Amount: {issue.get('sales_amount')}
Finance Amount: {issue.get('finance_amount')}
Difference: {issue.get('difference')}
Severity: {issue.get('severity')}
Description: {issue.get('description')}

Write a 2-sentence plain-English explanation for a business executive.
First sentence: what the problem is.
Second sentence: what caused it and what action to take."""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # free, fast
        messages=[
            {
                "role": "system",
                "content": "You are a data quality analyst writing brief, clear explanations for business executives. No technical jargon."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=150
    )
    return response.choices[0].message.content.strip()


def generate_explanations(sample_size=100):
    engine = get_engine()

    # Get the most severe issues first — prioritise CRITICAL and HIGH
    df = pd.read_sql("""
        SELECT * FROM data_quality_issues
        ORDER BY
            CASE severity
                WHEN 'CRITICAL' THEN 1
                WHEN 'HIGH'     THEN 2
                WHEN 'MEDIUM'   THEN 3
                ELSE 4
            END,
            confidence_pct DESC
        LIMIT %s
    """, engine, params=(sample_size,))

    log(f"Generating AI explanations for {len(df):,} issues...", "INFO")

    explanations = []
    for i, (_, row) in enumerate(df.iterrows()):
        try:
            explanation = explain_issue(row.to_dict())
            explanations.append({
                "issue_id":    row["issue_id"],
                "explanation": explanation
            })

            if (i + 1) % 10 == 0:
                log(f"Progress: {i+1}/{len(df)}", "INFO")
                time.sleep(1)  # rate limit buffer

        except Exception as e:
            log(f"Failed for issue {row['issue_id']}: {e}", "WARN")
            explanations.append({
                "issue_id":    row["issue_id"],
                "explanation": row["description"]  # fallback to original
            })

    # Write explanations back to MySQL
    df_exp = pd.DataFrame(explanations)

# Add ai_explanation column if it doesn't exist
    with engine.connect() as conn:
        from sqlalchemy import text

        # Check if column already exists before adding
        result = conn.execute(text("""
            SELECT COUNT(*) FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = :db
            AND TABLE_NAME = 'data_quality_issues'
            AND COLUMN_NAME = 'ai_explanation'
        """), {"db": config.DB_NAME})

        if result.scalar() == 0:
            conn.execute(text("""
                ALTER TABLE data_quality_issues
                ADD COLUMN ai_explanation TEXT
            """))
            conn.commit()
            log("Added ai_explanation column", "OK")
        else:
            log("ai_explanation column already exists", "INFO")

    # Update each row
    with engine.connect() as conn:
        from sqlalchemy import text
        for _, row in df_exp.iterrows():
            conn.execute(text("""
                UPDATE data_quality_issues
                SET ai_explanation = :exp
                WHERE issue_id = :id
            """), {"exp": row["explanation"], "id": int(row["issue_id"])})
        conn.commit()

    log(f"AI explanations written to data_quality_issues.ai_explanation", "OK")
    return df_exp


if __name__ == "__main__":
    df = generate_explanations(sample_size=50)
    print("\nSample explanations:")
    for _, row in df.head(3).iterrows():
        print(f"\nIssue {row['issue_id']}:\n{row['explanation']}")