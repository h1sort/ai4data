-- Reconciliación: seis meses que suman lo mismo que las transacciones.
SELECT *
FROM (SELECT count(*) AS meses, sum(transacciones) AS transacciones,
             round(sum(monto_con_iva), 2) AS con_iva, round(sum(monto_sin_iva), 2) AS sin_iva
      FROM ventas_mensuales)
WHERE meses <> 6 OR transacciones <> 500
   OR con_iva IS NULL OR abs(con_iva - 636206.00) > 0.005
   OR sin_iva IS NULL OR abs(sin_iva - 548453.45) > 0.005
