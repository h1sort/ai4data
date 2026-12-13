-- Set dorado: revenue de Finanzas (catálogo), S02 y S07 (caso/set_dorado_03.jsonl).
SELECT *
FROM (
    SELECT 'revenue Finanzas, sin IVA' AS metrica, round(sum(total_sin_iva), 2) AS valor, 548453.45 AS esperado FROM fct_ventas
    UNION ALL
    SELECT 'S02 Premium, con IVA', round(sum(total_con_iva) FILTER (WHERE segmento = 'Premium'), 2), 97199.00 FROM fct_ventas
    UNION ALL
    SELECT 'S07 Básico, sin IVA', round(sum(total_sin_iva) FILTER (WHERE segmento = 'Básico'), 2), 231812.07 FROM fct_ventas
)
WHERE valor IS NULL OR abs(valor - esperado) > 0.005
