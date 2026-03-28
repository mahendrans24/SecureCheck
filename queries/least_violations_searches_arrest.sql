SELECT
    v.violation_type AS violation,

    COUNT(*) AS total_violations,

    SUM(CASE 
            WHEN ts.search_conducted = TRUE THEN 1 
            ELSE 0 
        END) AS searches,

    ROUND(
        SUM(CASE 
                WHEN ts.search_conducted = TRUE THEN 1 
                ELSE 0 
            END) * 100.0 / COUNT(*),
        2
    ) AS search_rate,

    SUM(CASE 
            WHEN ts.is_arrested = TRUE THEN 1 
            ELSE 0 
        END) AS arrested,

    ROUND(
        SUM(CASE 
                WHEN ts.is_arrested = TRUE THEN 1 
                ELSE 0 
            END) * 100.0 / COUNT(*),
        2
    ) AS arrested_rate

FROM traffic_stops ts
JOIN violations v
    ON ts.violation_id = v.violation_id

GROUP BY v.violation_type

ORDER BY search_rate ASC, arrested_rate ASC, violation;