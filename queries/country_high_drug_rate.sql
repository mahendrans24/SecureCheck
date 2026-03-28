SELECT
    ts.country_name,
    ROUND(AVG(ts.drugs_related_stop)*100,2) AS drug_stop_rate
FROM traffic_stops ts
GROUP BY ts.country_name
ORDER BY drug_stop_rate DESC;
