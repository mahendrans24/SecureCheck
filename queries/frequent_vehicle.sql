SELECT
    ts.vehicle_number,
    COUNT(*) AS frequent_searches
FROM traffic_stops ts
WHERE ts.search_conducted = TRUE
GROUP BY ts.vehicle_number
ORDER BY frequent_searches DESC
LIMIT 10;