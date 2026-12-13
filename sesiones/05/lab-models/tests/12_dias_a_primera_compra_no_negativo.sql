-- Catálogo certificado (Tiempo a primera compra · Marketing): cuenta la primera compra
-- posterior al alta. Nadie compra antes de existir como cliente.
SELECT cliente, fecha_alta, primera_compra, dias_a_primera_compra
FROM dim_clientes
WHERE dias_a_primera_compra < 0 OR primera_compra < fecha_alta
