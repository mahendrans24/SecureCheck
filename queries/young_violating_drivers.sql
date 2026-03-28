SELECT
    v.violation_type,
    COUNT(*) AS frequent_violations
FROM traffic_stops ts
JOIN drivers d ON ts.driver_id = d.driver_id
JOIN violations v ON ts.violation_id = v.violation_id
WHERE d.driver_age < 25
GROUP BY v.violation_type
ORDER BY frequent_violations DESC;