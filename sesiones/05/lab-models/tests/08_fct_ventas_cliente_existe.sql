-- Relación: cada venta apunta a un cliente de dim_clientes, con su región y segmento.
SELECT f.id, f.cliente, f.region, f.segmento
FROM fct_ventas f
LEFT JOIN dim_clientes d ON d.cliente = f.cliente
WHERE d.cliente IS NULL OR f.region IS NULL OR f.segmento IS NULL
