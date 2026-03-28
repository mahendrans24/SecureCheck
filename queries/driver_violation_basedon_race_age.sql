SELECT
    a.violation_type,
    a.driver_race,
    a.age_group,

    COUNT(*) AS group_stops,
    v.total_violation_stops,

    ROUND(
        COUNT(*) * 100.0 / v.total_violation_stops,
        2
    ) AS percent_of_violation

FROM
(
    SELECT
        v.violation_type,
        d.driver_race,

        CASE
            WHEN d.driver_age < 25 THEN 'Teen'
            WHEN d.driver_age BETWEEN 25 AND 40 THEN 'Youth'
            WHEN d.driver_age BETWEEN 41 AND 60 THEN 'Mid-Age'
            ELSE 'Senior'
        END AS age_group

    FROM traffic_stops ts
    JOIN drivers d
        ON ts.driver_id = d.driver_id
    JOIN violations v
        ON ts.violation_id = v.violation_id

) a

JOIN
(
    SELECT
        v.violation_type,
        COUNT(*) AS total_violation_stops

    FROM traffic_stops ts
    JOIN violations v
        ON ts.violation_id = v.violation_id

    GROUP BY v.violation_type
) v

ON a.violation_type = v.violation_type

GROUP BY
    a.violation_type,
    a.driver_race,
    a.age_group,
    v.total_violation_stops

ORDER BY
    a.violation_type,
    percent_of_violation DESC;
