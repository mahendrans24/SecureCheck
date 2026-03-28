SELECT
    CASE
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 6 AND 11 THEN 'Morning'
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 12 AND 16 THEN 'Afternoon'
        WHEN EXTRACT(HOUR FROM ts.stop_time) BETWEEN 17 AND 21 THEN 'Evening'
        ELSE 'Night'
    END AS time_of_day,

    COUNT(*) AS total_stops

FROM traffic_stops ts
GROUP BY time_of_day
ORDER BY total_stops DESC;
