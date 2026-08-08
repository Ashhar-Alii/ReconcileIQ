CREATE OR REPLACE VIEW vw_executive_summary AS
SELECT
    (SELECT COUNT(*) FROM reconciliation_sales)                         AS total_records,
    (SELECT COUNT(*) FROM data_quality_issues)                          AS total_issues,
    (SELECT COUNT(*) FROM data_quality_issues WHERE issue_type LIKE 'MISSING%') AS missing_records,
    (SELECT COUNT(*) FROM data_quality_issues WHERE issue_type = 'DUPLICATE_CUSTOMER') AS duplicate_records,
    (SELECT COUNT(*) FROM data_quality_issues WHERE issue_type = 'ANOMALY')            AS anomalies_detected,
    ROUND(
        100 - (
            (SELECT COUNT(*) FROM data_quality_issues) * 100.0 /
            (SELECT COUNT(*) FROM reconciliation_sales)
        ),
    2)                                                                  AS overall_quality_score;