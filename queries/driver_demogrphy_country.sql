SELECT
    ts.country_name,

    CASE
        WHEN d.driver_age < 25 THEN 'Under 25'
        WHEN d.driver_age BETWEEN 25 AND 40 THEN '25-40'
        WHEN d.driver_age BETWEEN 41 AND 60 THEN '41-60'
        ELSE '60+'
    END AS age_group,

    d.driver_gender,
    d.driver_race,

    COUNT(*) AS total_stops

FROM traffic_stops ts
JOIN drivers d ON ts.driver_id = d.driver_id

GROUP BY ts.country_name, age_group, d.driver_gender, d.driver_race
ORDER BY ts.country_name, total_stops DESC;