# Regras de Negócio — Auditoria de Pedidos e Qualidade de Saída

Este documento define as regras obrigatórias para liberação, faturamento e expedição de equipamentos no sistema corporativo.

## Regras Validadas

* **RN01 — Bloqueio de saída:** Nenhum pedido pode constar como `EM_ROTA` ou `ENTREGUE` na expedição se o campo `inspecao_saida` no sistema não estiver com status `APROVADA`.
* **RN02 — Cadastro válido:** Todo pedido precisa ter `cep_entrega` com exatamente 8 dígitos numéricos e `valor_total` maior que zero.
* **RN03 — Alçada de desconto:** Descontos acima de `15%` exigem o preenchimento obrigatório do código do gestor responsável no campo `aprovador_desconto`.
* **RN04 — Conciliação e unicidade:** Não pode existir `pedido_id` duplicado na base de expedição, e todo pedido enviado para transporte deve estar com status `FATURADO` no sistema.
* **RN05 — Conciliação e unicidade:** Não pode existir `pedido_id` duplicado na base de expedição, e todo pedido enviado para transporte deve estar com status `FATURADO` no sistema.