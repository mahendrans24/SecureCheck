SELECT
    ts.country_name,
    COUNT(*) AS total_searches
FROM traffic_stops ts
WHERE ts.search_conducted = TRUE
GROUP BY ts.country_name
ORDER BY total_searches DESC;