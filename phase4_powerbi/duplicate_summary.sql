CREATE OR REPLACE VIEW vw_duplicate_summary AS
SELECT
    order_id,
    description                         AS duplicate_detail,
    confidence_pct,
    detected_at,
    COALESCE(suggestion, 'Review manually') AS recommended_action
FROM data_quality_issues
WHERE issue_type = 'DUPLICATE_CUSTOMER'
ORDER BY confidence_pct DESC;