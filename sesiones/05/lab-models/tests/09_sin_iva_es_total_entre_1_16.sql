-- Unidades: sin IVA es el total entre 1.16, fila por fila.
SELECT id, total_con_iva, total_sin_iva, total_con_iva / 1.16 AS esperado
FROM fct_ventas
WHERE total_sin_iva IS NULL OR abs(total_sin_iva - total_con_iva / 1.16) > 0.005
