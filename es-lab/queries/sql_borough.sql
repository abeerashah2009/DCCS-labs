SELECT pickup_borough AS borough,
       COUNT(*) AS trips,
       ROUND(AVG(fare), 2) AS avg_fare,
       ROUND(SUM(total), 0) AS revenue
FROM "taxi-trips"
WHERE pickup_borough IS NOT NULL
GROUP BY pickup_borough
ORDER BY trips DESC
LIMIT 10
