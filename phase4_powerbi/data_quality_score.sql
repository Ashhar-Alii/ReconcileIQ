CREATE OR REPLACE VIEW vw_data_quality_score AS
SELECT
    source_system                               AS department,
    COUNT(*)                                    AS total_issues,
    SUM(CASE WHEN severity = 'CRITICAL' THEN 1 ELSE 0 END) AS critical_count,
    SUM(CASE WHEN severity = 'HIGH'     THEN 1 ELSE 0 END) AS high_count,
    SUM(CASE WHEN severity = 'MEDIUM'   THEN 1 ELSE 0 END) AS medium_count,
    SUM(CASE WHEN severity = 'LOW'      THEN 1 ELSE 0 END) AS low_count,
    ROUND(
        100 - (COUNT(*) * 100.0 /
            (SELECT COUNT(*) FROM reconciliation_sales)),
    2)                                          AS quality_score_pct
FROM data_quality_issues
GROUP BY source_system;