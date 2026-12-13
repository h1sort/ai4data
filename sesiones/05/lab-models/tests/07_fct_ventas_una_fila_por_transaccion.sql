-- Granularidad: una fila por transacción. Un join mal hecho multiplica (fan-out) o pierde filas.
SELECT *
FROM (SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS ids, (SELECT COUNT(*) FROM transacciones) AS esperado FROM fct_ventas)
WHERE filas <> esperado OR ids <> esperado
