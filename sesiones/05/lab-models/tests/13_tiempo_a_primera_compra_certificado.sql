-- Valor certificado: promedio de días a la primera compra de los clientes dados de alta en 2026.
SELECT *
FROM (SELECT round(avg(dias_a_primera_compra), 1) AS valor, 25.3 AS esperado
      FROM dim_clientes
      WHERE fecha_alta >= DATE '2026-01-01')
WHERE valor IS NULL OR abs(valor - esperado) > 0.001
