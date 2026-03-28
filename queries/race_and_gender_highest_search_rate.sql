SELECT
    ts.country_name,
    d.driver_gender,
    COUNT(*) AS gender_distribution
FROM traffic_stops ts
JOIN drivers d ON ts.driver_id = d.driver_id
GROUP BY ts.country_name, d.driver_gender
ORDER BY ts.country_name, gender_distribution DESC;
    