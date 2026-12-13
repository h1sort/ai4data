-- Reconciliación: el modelo no pierde ni duplica filas del caso (500).
SELECT *
FROM (SELECT (SELECT COUNT(*) FROM stg_transacciones) AS filas, (SELECT COUNT(*) FROM transacciones) AS esperado)
WHERE filas <> esperado
