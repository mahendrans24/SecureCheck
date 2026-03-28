SELECT
    CASE
        WHEN d.driver_age BETWEEN 0 AND 20 THEN '0-20'
        WHEN d.driver_age BETWEEN 21 AND 30 THEN '21-30'
        WHEN d.driver_age BETWEEN 31 AND 40 THEN '31-40'
        WHEN d.driver_age BETWEEN 41 AND 50 THEN '41-50'
        WHEN d.driver_age BETWEEN 51 AND 60 THEN '51-60'
        ELSE '60+'
    END AS age_group,

    AVG(ts.is_arrested) AS arrest_rate

FROM traffic_stops ts
JOIN drivers d ON ts.driver_id = d.driver_id

GROUP BY age_group
ORDER BY arrest_rate DESC;