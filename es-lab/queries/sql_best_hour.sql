SELECT pickup_hour AS hour,
       COUNT(*) AS trips,
       AVG(tip_pct) AS avg_tip
FROM "taxi-trips"
WHERE payment = 'credit card'
GROUP BY pickup_hour
LIMIT 24
