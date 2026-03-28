SELECT
    CASE
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 6 AND 11 THEN 'Morning'
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 12 AND 15 THEN 'Afternoon'
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 16 AND 20 THEN 'Evening'
        ELSE 'Night'
    END AS time_of_day,

    COUNT(*) AS total_stops,

    SUM(ts.is_arrested) AS arrests,

    ROUND(
        SUM(ts.is_arrested) * 100.0 / COUNT(*),
        2
    ) AS arrest_rate_percent

FROM traffic_stops ts
GROUP BY time_of_day
ORDER BY arrest_rate_percent DESC;
