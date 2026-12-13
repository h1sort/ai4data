-- Granularidad: una fila por cliente.
SELECT cliente, COUNT(*) AS veces
FROM dim_clientes
GROUP BY cliente
HAVING COUNT(*) > 1
