-- Dos definiciones de cliente activo, una columna por área (caso/diccionario.md).
-- Set dorado: Finanzas 97 (S10), Marketing 90 (S08, S10).
SELECT *
FROM (SELECT count(*) FILTER (WHERE activo_finanzas) AS finanzas, 97 AS esperado_finanzas,
             count(*) FILTER (WHERE activo_marketing) AS marketing, 90 AS esperado_marketing
      FROM dim_clientes)
WHERE finanzas IS DISTINCT FROM esperado_finanzas OR marketing IS DISTINCT FROM esperado_marketing
