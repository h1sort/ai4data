-- Regla del diccionario: total = cantidad × precio_unitario.
SELECT id, cantidad, precio_unitario, total
FROM stg_transacciones
WHERE total IS NULL OR abs(cantidad * precio_unitario - total) > 0.005
