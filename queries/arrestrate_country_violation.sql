SELECT
    ts.country_name,
    v.violation_type,

    COUNT(*) AS total_stops,

    SUM(ts.is_arrested) AS total_arrests,

    ROUND(SUM(ts.is_arrested)*100/COUNT(*),2) AS arrest_rate

FROM traffic_stops ts
JOIN violations v ON ts.violation_id = v.violation_id

GROUP BY ts.country_name, v.violation_type
ORDER BY ts.country_name, arrest_rate DESC;
