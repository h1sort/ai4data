-- Rango del caso: del 1 de enero al 30 de junio de 2026.
SELECT id, fecha
FROM stg_transacciones
WHERE fecha IS NULL OR fecha < DATE '2026-01-01' OR fecha > DATE '2026-06-30'
