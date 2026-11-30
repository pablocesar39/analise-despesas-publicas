from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def limpar_moeda(serie):
    return pd.to_numeric(
        serie.astype(str)
        .str.replace("R$", "", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip(),
        errors="coerce"
    )

df_emp = pd.read_csv("C:/Users/pablo/Documents/vs code projetos/projeto_final/tratados/Empenhos_Tratado.csv", low_memory=False)
df_pag = pd.read_csv("projeto_final/tratados/Pagamentos_Tratado.csv", low_memory=False)
df_fav = pd.read_csv("projeto_final/tratados/Favorecidos_Tratado.csv", low_memory=False)

# Identifica coluna de valor monetário se existir
col_valor_fav = next((c for c in ["Valor_Numerico", "Valor do Pagamento em R$", "Valor Recebido (R$)"] if c in df_fav.columns), None)
if col_valor_fav and col_valor_fav != "Valor_Numerico":
    df_fav["Valor_Numerico"] = limpar_moeda(df_fav[col_valor_fav])

# 1. MÉDIA E MEDIANA
print("=== 1. MÉDIA E MEDIANA ===")
if "Valor_Numerico" in df_fav.columns:
    s = df_fav["Valor_Numerico"].dropna()
    print(f"Média: R$ {s.mean():,.2f} | Mediana: R$ {s.median():,.2f}")
else:
    print(f"Total de linhas -> Empenhos: {len(df_emp)}, Pagamentos: {len(df_pag)}, Favorecidos: {len(df_fav)}")

# 2. DISTRIBUIÇÃO POR CATEGORIA
print("\n=== 2. DISTRIBUIÇÃO ===")
if "Tipo Documento" in df_emp.columns:
    print(df_emp["Tipo Documento"].value_counts().head(5))

# 3. OUTLIERS (Método IQR)
print("\n=== 3. OUTLIERS (IQR) ===")
if "Valor_Numerico" in df_fav.columns:
    s = df_fav["Valor_Numerico"].dropna()
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    limite_sup = q3 + 1.5 * iqr
    outliers = df_fav[df_fav["Valor_Numerico"] > limite_sup]
    print(f"Limite superior: R$ {limite_sup:,.2f} | Qtd outliers: {len(outliers)}")
    print(outliers[["Valor_Numerico"]].sort_values("Valor_Numerico", ascending=False).head(5))

# 4. DISPERSÃO / COMPARAÇÃO ENTRE DIAS
print("\n=== 4. DISPERSÃO TEMPORAL ===")
col_data = next((c for c in ["Data Emissão", "Data Pagamento"] if c in df_pag.columns), None)
if col_data:
    datas = pd.to_datetime(df_pag[col_data], errors="coerce").dt.date
    print(datas.value_counts().sort_index())

# 5. AGRUPAMENTO / RELACIONAMENTO (Ex: Top Órgãos ou Dia da Semana)
print("\n=== 5. AGRUPAMENTO / RELACIONAMENTO ===")
if "Dia_Semana" in df_emp.columns:
    print(df_emp["Dia_Semana"].value_counts())
elif "Órgão Superior" in df_emp.columns:
    print(df_emp["Órgão Superior"].value_counts().head(5))

  

SAIDA_DIR = Path(__file__).resolve().parent

# 1. Tabela resumo das métricas principais
resumo = pd.DataFrame({
    "Metrica": [
        "Media_Valor_Numerico",
        "Mediana_Valor_Numerico",
        "Limite_Superior_IQR",
        "Qtd_Outliers_IQR",
        "Registros_2026_01_08",
        "Registros_2026_01_09"
    ],
    "Valor": [
        round(df_fav["Valor_Numerico"].mean(), 2),
        round(df_fav["Valor_Numerico"].median(), 2),
        round(limite_sup, 2),
        int(len(outliers)),
        int(datas.value_counts().get(pd.to_datetime("2026-01-08").date(), 0)),
        int(datas.value_counts().get(pd.to_datetime("2026-01-09").date(), 0))
    ]
})
resumo.to_csv(SAIDA_DIR / "resumo_eda.csv", index=False)

# 2. Gráfico de barras: Registros por Data de Emissão
contagem_datas = datas.value_counts().sort_index()
plt.figure(figsize=(7, 4))
plt.bar(contagem_datas.index.astype(str), contagem_datas.values)
plt.title("Volume de Registros por Data de Emissao")
plt.xlabel("Data")
plt.ylabel("Quantidade de Registros")
plt.tight_layout()
plt.savefig(SAIDA_DIR / "grafico_volume_por_data.png", dpi=150)
plt.close()

# 3. Gráfico de barras: Top 5 Maiores Valores (Outliers)
top5_outliers = outliers.sort_values("Valor_Numerico", ascending=False).head(5)
plt.figure(figsize=(8, 4))
plt.bar(top5_outliers.index.astype(str), top5_outliers["Valor_Numerico"] / 1e6)
plt.title("Top 5 Maiores Valores Identificados como Outliers (em R$ Milhoes)")
plt.xlabel("Indice do Registro")
plt.ylabel("Valor (R$ Milhoes)")
plt.tight_layout()
plt.savefig(SAIDA_DIR / "grafico_top5_outliers.png", dpi=150)
plt.close()
    
print("Graficos e tabela resumo salvos na pasta do script.")
