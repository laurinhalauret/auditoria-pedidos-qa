-- RN01: Pedidos em rota ou entregues sem inspeção de saída aprovada
SELECT 
    s.pedido_id, 
    s.cliente, 
    s.inspecao_saida, 
    e.status_entrega
FROM pedidos_sistema s
INNER JOIN expedicao_logistica e ON s.pedido_id = e.pedido_id
WHERE e.status_entrega IN ('EM_ROTA', 'ENTREGUE')
  AND s.inspecao_saida != 'APROVADA';

-- RN04: Pedidos enviados para expedição com status diferente de FATURADO
SELECT 
    s.pedido_id, 
    s.cliente, 
    s.status_sistema, 
    e.status_entrega
FROM pedidos_sistema s
INNER JOIN expedicao_logistica e ON s.pedido_id = e.pedido_id
WHERE s.status_sistema != 'FATURADO';