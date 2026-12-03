SELECT HISTOGRAM(pickup, INTERVAL 1 DAY) AS day,
       COUNT(*) AS trips,
       ROUND(SUM(total), 2) AS revenue
FROM "taxi-trips"
GROUP BY day
ORDER BY day
LIMIT 5
