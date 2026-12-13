-- Catálogo certificado (Mejor mes · Operaciones): "el mes con más transacciones".
-- Si dos meses empatan, ORDER BY ... LIMIT 1 escoge uno sin avisar. Este test pide un solo ganador.
SELECT mes, transacciones
FROM ventas_mensuales
WHERE transacciones = (SELECT max(transacciones) FROM ventas_mensuales)
QUALIFY count(*) OVER () > 1
