-- Todos los clientes, también los que nunca compraron (con 0 compras, no NULL).
-- Un INNER JOIN contra transacciones los pierde.
SELECT c.cliente, d.compras, coalesce(t.n, 0) AS esperado
FROM clientes c
LEFT JOIN dim_clientes d ON d.cliente = c.cliente
LEFT JOIN (SELECT cliente, COUNT(*) AS n FROM transacciones GROUP BY cliente) t ON t.cliente = c.cliente
WHERE d.cliente IS NULL OR d.compras IS DISTINCT FROM coalesce(t.n, 0)
