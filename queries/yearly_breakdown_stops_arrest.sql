SELECT
    ts.country_name,
    YEAR(ts.stop_date) AS stop_year,
    COUNT(*) AS total_stops,
    SUM(ts.is_arrested) AS total_arrests,
    ROUND(SUM(ts.is_arrested) * 100.0 / COUNT(*), 2) AS arrest_rate

FROM traffic_stops ts

GROUP BY ts.country_name, stop_year
ORDER BY stop_year, ts.country_name;