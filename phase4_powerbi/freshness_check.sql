CREATE OR REPLACE VIEW vw_data_freshness AS
SELECT
    source_system                               AS dataset,
    MAX(detected_at)                            AS last_scanned,
    MIN(detected_at)                            AS first_scanned,
    TIMESTAMPDIFF(HOUR, MAX(detected_at), NOW()) AS hours_since_last_scan,
    COUNT(*)                                    AS total_issues_found
FROM data_quality_issues
GROUP BY source_system;