SELECT
    v.violation_type,

    COUNT(*) AS total_stops,

    SUM(ts.search_conducted) AS searches,

    ROUND(SUM(ts.search_conducted)*100/COUNT(*),2) AS search_rate,

    SUM(ts.is_arrested) AS arrests,

    ROUND(SUM(ts.is_arrested)*100/COUNT(*),2) AS arrest_rate

FROM traffic_stops ts
JOIN violations v ON ts.violation_id = v.violation_id

GROUP BY v.violation_type
ORDER BY search_rate DESC, arrest_rate DESC;