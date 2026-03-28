SELECT
    v.violation_type,

    COUNT(*) OVER (PARTITION BY v.violation_type) AS total_stops,

    SUM(
        CASE WHEN ts.search_conducted = TRUE THEN 1 ELSE 0 END
    ) OVER (PARTITION BY v.violation_type) AS total_searches,

    ROUND(
        SUM(
            CASE WHEN ts.search_conducted = TRUE THEN 1 ELSE 0 END
        ) OVER (PARTITION BY v.violation_type)
        * 100.0
        /
        COUNT(*) OVER (PARTITION BY v.violation_type),
        2
    ) AS search_rate_percent,

    SUM(
        CASE WHEN ts.is_arrested = TRUE THEN 1 ELSE 0 END
    ) OVER (PARTITION BY v.violation_type) AS total_arrests,

    ROUND(
        SUM(
            CASE WHEN ts.is_arrested = TRUE THEN 1 ELSE 0 END
        ) OVER (PARTITION BY v.violation_type)
        * 100.0
        /
        COUNT(*) OVER (PARTITION BY v.violation_type),
        2
    ) AS arrest_rate_percent

FROM traffic_stops ts
JOIN violations v
    ON ts.violation_id = v.violation_id

ORDER BY arrest_rate_percent DESC;
