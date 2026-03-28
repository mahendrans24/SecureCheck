SELECT
    v.violation_type,

    ROUND(
        AVG(
            CASE ts.stop_duration
                WHEN '0-15 Min' THEN 7.5
                WHEN '16-30 Min' THEN 23
                WHEN '30+ Min' THEN 45
            END
        ),2
    ) AS avg_stop_duration

FROM traffic_stops ts
JOIN violations v ON ts.violation_id = v.violation_id

GROUP BY v.violation_type
ORDER BY avg_stop_duration DESC;