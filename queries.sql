REPORT A: Plant Generation Report

SELECT
    p.name AS plant_name,
    COUNT(r.id) AS reading_count,
    COALESCE(SUM(r.generation_mwh), 0) AS total_generation
FROM app_plant p
LEFT JOIN app_reading r
    ON p.name = r.plant_id
GROUP BY p.name
ORDER BY p.name;



 REPORT B: Plant Type Summary


SELECT
    p.plant_type,
    COUNT(p.name) AS plant_count,
    SUM(p.capacity_mw) AS total_capacity,
    COALESCE(SUM(pg.total_generation), 0) AS total_generation
FROM app_plant p
LEFT JOIN (
    SELECT
        plant_id,
        SUM(generation_mwh) AS total_generation
    FROM app_reading
    GROUP BY plant_id
) pg
    ON p.name = pg.plant_id
GROUP BY p.plant_type;



 REPORT C: Low Generation Report
 Replace ? with the desired generation limit.


SELECT
    p.name AS plant_name,
    r.date,
    r.generation_mwh
FROM app_reading r
JOIN app_plant p
    ON r.plant_id = p.name
WHERE r.generation_mwh < ?
ORDER BY r.generation_mwh ASC;
