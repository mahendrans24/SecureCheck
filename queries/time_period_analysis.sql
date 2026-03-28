SELECT
    y.stop_year,
    m.stop_month,
    m.monthly_stops,
    y.yearly_stops,

    ROUND(
        m.monthly_stops * 100.0 / y.yearly_stops,
        2
    ) AS percent_of_year

FROM
(
    SELECT
        YEAR(stop_date) AS stop_year,
        COUNT(*) AS yearly_stops
    FROM traffic_stops
    GROUP BY stop_year
) y

JOIN
(
    SELECT
        YEAR(stop_date) AS stop_year,
        MONTH(stop_date) AS stop_month,
        COUNT(*) AS monthly_stops
    FROM traffic_stops
    GROUP BY stop_year, stop_month
) m

ON y.stop_year = m.stop_year

ORDER BY y.stop_year, m.stop_month;

