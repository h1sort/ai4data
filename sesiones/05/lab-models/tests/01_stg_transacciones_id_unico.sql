-- Granularidad: un id por transacción.
SELECT id, COUNT(*) AS veces
FROM stg_transacciones
GROUP BY id
HAVING COUNT(*) > 1
