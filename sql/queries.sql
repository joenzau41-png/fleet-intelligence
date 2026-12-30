-- 1. Who idles the most?
SELECT vehicle_id, driver, ROUND(AVG(idle_minutes), 1) AS avg_idle
FROM trips
GROUP BY vehicle_id, driver
ORDER BY avg_idle DESC
LIMIT 3;

-- 2. Who speeds the most?
SELECT vehicle_id, driver, SUM(max_speed_kmh > 90) AS speeding_days
FROM trips
GROUP BY vehicle_id, driver
ORDER BY speeding_days DESC
LIMIT 3;

-- 3. Who is the thirstiest?
SELECT vehicle_id, driver,
       ROUND(SUM(distance_km) / SUM(fuel_litres), 1) AS km_per_litre
FROM trips
GROUP BY vehicle_id, driver
ORDER BY km_per_litre
LIMIT 3;