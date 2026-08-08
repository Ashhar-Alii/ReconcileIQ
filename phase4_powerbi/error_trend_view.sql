CREATE OR REPLACE VIEW vw_error_trend AS
SELECT
    DATE_FORMAT(detected_at, '%Y-%m')   AS month,
    issue_type,
    severity,
    COUNT(*)                            AS issue_count
FROM data_quality_issues
GROUP BY
    DATE_FORMAT(detected_at, '%Y-%m'),
    issue_type,
    severity
ORDER BY month ASC;
