-- 1. Łączny czas i liczba przestojów wg przyczyny + opis z tabeli słownikowej
SELECT
    e.reason_code,
    COALESCE(r.category, 'OTHER') AS category,
    COALESCE(r.description, 'Brak opisu w słowniku') AS description,
    COUNT(*) AS incidents_count,
    ROUND(SUM(e.duration_min), 1) AS total_downtime_min,
    ROUND(AVG(e.duration_min), 1) AS avg_downtime_min,
    ROUND(
        100.0 * SUM(e.duration_min) / SUM(SUM(e.duration_min)) OVER (),
        1
    ) AS share_of_total_pct
FROM downtime_events e
LEFT JOIN reason_codes r ON e.reason_code = r.reason_code
GROUP BY e.reason_code, r.category, r.description
ORDER BY total_downtime_min DESC;

-- 2. Które maszyny generują najwięcej przestojów i jaki jest ich najczęstszy powód?
SELECT
    machine_id,
    COUNT(*) AS incidents_count,
    ROUND(SUM(duration_min), 1) AS total_downtime_min,
    ROUND(AVG(duration_min), 1) AS avg_downtime_min
FROM downtime_events
GROUP BY machine_id
ORDER BY total_downtime_min DESC;

-- 3. Rozkład przestojów wg zmian / pór doby (prosty podział na 3 zmiany)
SELECT
    CASE
        WHEN hour BETWEEN 6 AND 13 THEN 'Zmiana 1 (06:00-13:59)'
        WHEN hour BETWEEN 14 AND 21 THEN 'Zmiana 2 (14:00-21:59)'
        ELSE 'Zmiana 3 (22:00-05:59)'
    END AS shift_name,
    COUNT(*) AS incidents_count,
    ROUND(SUM(duration_min), 1) AS total_downtime_min
FROM downtime_events
GROUP BY shift_name
ORDER BY total_downtime_min DESC;
