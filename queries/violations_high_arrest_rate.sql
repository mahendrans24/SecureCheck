SELECT
    v.violation_type,

    COUNT(*) AS total_stops,

    SUM(ts.is_arrested) AS total_arrests,

    ROUND(
        SUM(ts.is_arrested)*100.0/COUNT(*),
        2
    ) AS arrest_rate_percent

FROM traffic_stops ts
JOIN violations v ON ts.violation_id = v.violation_id

GROUP BY v.violation_type
ORDER BY arrest_rate_percent DESC
LIMIT 5;
