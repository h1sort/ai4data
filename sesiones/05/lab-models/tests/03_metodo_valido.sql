-- Valores aceptados: los cuatro métodos del diccionario.
SELECT id, metodo
FROM stg_transacciones
WHERE metodo IS NULL OR metodo NOT IN ('TDC', 'TDD', 'EFECTIVO', 'SPEI')
