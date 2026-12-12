USE epic_analytics;
SELECT * FROM event_lifts ORDER BY lift_pct DESC;
SELECT year, spending_usd_m, LAG(spending_usd_m) OVER(ORDER BY year) AS previous_spend FROM annual;
WITH ranked AS (SELECT game,lift_pct,RANK() OVER(ORDER BY lift_pct DESC) AS position FROM event_lifts) SELECT * FROM ranked;
CALL get_events();
