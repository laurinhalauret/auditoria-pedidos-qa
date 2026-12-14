import pandas as pd

# Carrega as bases mantendo o zero à esquerda nos CEPs
sistema = pd.read_csv("pedidos_sistema.csv", dtype={"cep_entrega": str})
expedicao = pd.read_csv("expedicao_logistica.csv")

# 1. Duplicidade na expedição (RN04)
duplicados = expedicao[expedicao.duplicated("pedido_id", keep=False)]

# Cruzamento das duas bases pelo ID do pedido
base = pd.merge(sistema, expedicao, on="pedido_id", how="inner")

# 2. Saiu sem inspeção aprovada (RN01)
sem_inspecao = base[
    (base["status_entrega"].isin(["ENTREGUE", "EM_ROTA"]))
    & (base["inspecao_saida"] != "APROVADA")
]

# 3. CEP inválido ou valor negativo/zerado (RN02)
cadastro_ruim = base[
    (base["cep_entrega"].str.len() != 8) | (base["valor_total"] <= 0)
]

# 4. Desconto acima de 15% sem aprovador (RN03)
desconto_irregular = base[
    (base["desconto_pct"] > 15) & (base["aprovador_desconto"].isna())
]

# 5. Pedido não faturado enviado para expedição (RN04)
status_divergente = base[base["status_sistema"] != "FATURADO"]

print("=== RELATÓRIO DE AUDITORIA DE PEDIDOS ===\n")
print("1. Duplicados na expedição (RN04):")
print(duplicados[["pedido_id", "rastreio", "status_entrega"]], "\n")

print("2. Enviados sem inspeção aprovada (RN01):")
print(sem_inspecao[["pedido_id", "inspecao_saida", "status_entrega"]], "\n")

print("3. Cadastro ou valor inválido (RN02):")
print(cadastro_ruim[["pedido_id", "cep_entrega", "valor_total"]], "\n")

print("4. Desconto > 15% sem aprovação (RN03):")
print(desconto_irregular[["pedido_id", "desconto_pct", "aprovador_desconto"]], "\n")

print("5. Status divergente do faturamento (RN04):")
print(status_divergente[["pedido_id", "status_sistema", "status_entrega"]])

print("5. Status divergente do faturamento (RN05):")
print(status_divergente[["pedido_id", "status_sistema", "status_entrega"]])