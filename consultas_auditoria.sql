-- RN05: Pedidos faturados no sistema sem registro na expedição
SELECT 
    s.pedido_id, 
    s.cliente, 
    s.status_sistema, 
    e.status_entrega
FROM pedidos_sistema s
LEFT JOIN expedicao_logistica e ON s.pedido_id = e.pedido_id
WHERE s.status_sistema = 'FATURADO'
  AND e.pedido_id IS NULL;