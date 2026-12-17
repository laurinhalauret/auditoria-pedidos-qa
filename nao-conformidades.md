# Relatório de Não-Conformidades & RCA

## [QA-07] Violação de SLA de Entrega e Ausência de Data de Compra (RN07)

- **Data de referência da auditoria:** 2026-12-15
- **Severidade:** Média (risco de atraso ao cliente e perda de rastreabilidade)

![Evidência SLA de entrega RN07](evidencias/QA-07-sla-entrega.png)

### Registros afetados (> 4 dias corridos sem status `ENTREGUE`)
| pedido_id | cliente | transportadora | rastreio | status_entrega | data_envio | dias_em_aberto | Observação cruzada |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PED-1004 | Escritório Alfa | Jadlog | JD9004SP | EM_ROTA | 2026-12-10 | 5 | Desconto de 18% aprovado (`GER-04`); atraso exclusivamente logístico. |
| PED-1005 | Construtora Horizonte | Loggi | LG9005SP | EM_ROTA | 2026-12-10 | 5 | Também viola a **RN03** (desconto de 22% sem aprovador). |

### Pontos de atenção adicionais (monitoramento preventivo)
- **`PED-1008`** (`Escola Futuro`, Jadlog) e **`PED-1007`** (`AutoPeças Centro`, Total Express) foram registrados em `2026-12-11` (**4 dias em aberto**) e estão no limite do SLA.

### Achado de Requisitos / Causa Raiz Provável (RCA)
1. **Atraso operacional:** pedidos seguem com status `EM_ROTA` após 5 dias sem atualização de entrega pelas transportadoras Jadlog e Loggi.
2. **Lacuna na base de origem:** a tabela `pedidos_sistema.csv` não possui coluna de data da compra/faturamento (`data_pedido`), o que impede validar automaticamente se algum envio ocorreu *antes* da compra.

### Ação Corretiva Recomendada
- Acionar **Jadlog** (`JD9004SP`) e **Loggi** (`LG9005SP`) para confirmação de entrega ou abertura de acareação.
- Priorizar revisão do **`PED-1005`** junto ao Comercial antes de novas liberações (desconto irregular).
- Solicitar inclusão da coluna `data_pedido` na exportação do sistema de vendas.