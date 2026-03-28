SELECT
    ts.vehicle_number,
    COUNT(*) AS drug_related_stops
FROM traffic_stops ts
WHERE ts.drugs_related_stop = TRUE
GROUP BY ts.vehicle_number
ORDER BY drug_related_stops DESC
LIMIT 10;
