-- stg_transacciones · una fila por transacción, con las columnas derivadas que usan los demás modelos.
-- Ejemplo de estilo: un SELECT, nombres en español como en el caso, un comentario por columna derivada.
SELECT
    id,
    fecha,
    cliente,
    comercio,
    metodo,
    cantidad,
    precio_unitario,
    total,                                  -- con IVA (16%), como viene en el caso
    total / 1.16 AS total_sin_iva,          -- sin redondear: se redondea al final, nunca por fila
    strftime(fecha, '%Y-%m') AS mes
FROM transacciones
