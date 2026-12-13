-- Reconciliación: todos los clientes del caso (120), con y sin compras.
SELECT *
FROM (SELECT (SELECT COUNT(*) FROM stg_clientes) AS filas, (SELECT COUNT(*) FROM clientes) AS esperado)
WHERE filas <> esperado
