-- RN06: Envios na expedição sem pedido cadastrado no sistema
SELECT 
    e.pedido_id, 
    e.transportadora, 
    e.status_entrega,
    s.cliente
FROM expedicao_logistica e
LEFT JOIN pedidos_sistema s ON e.pedido_id = s.pedido_id
WHERE s.pedido_id IS NULL;