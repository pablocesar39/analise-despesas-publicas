from pathlib import Path
import numpy as np
import pandas as pd


def limpar_moeda(serie: pd.Series) -> pd.Series:
  return pd.to_numeric(
      serie.astype(str)
      .str.replace("R$", "", regex=False)
      .str.replace(".", "", regex=False)
      .str.replace(",", ".", regex=False)
      .str.strip(),
      errors="coerce",
  )


print(
    "Iniciando o carregamento e consolidação das bases (Dias 8 e 9)..."
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "projeto final"
TRATADOS_DIR = BASE_DIR / "tratados"
TRATADOS_DIR.mkdir(parents=True, exist_ok=True)

# 1. Carregar os arquivos do dia 8 e do dia 9
df_emp_8 = pd.read_csv(
    DATA_DIR / "20260108_Despesas_Empenho.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_emp_9 = pd.read_csv(
    DATA_DIR / "20260109_Despesas_Empenho.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_empenho = pd.concat([df_emp_8, df_emp_9], ignore_index=True)

df_pag_8 = pd.read_csv(
    DATA_DIR / "20260108_Despesas_Pagamento.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_pag_9 = pd.read_csv(
    DATA_DIR / "20260109_Despesas_Pagamento.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_pagamento = pd.concat([df_pag_8, df_pag_9], ignore_index=True)

df_fav_8 = pd.read_csv(
    DATA_DIR / "20260108_Despesas_Pagamento_FavorecidosFinais.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_fav_9 = pd.read_csv(
    DATA_DIR / "20260109_Despesas_Pagamento_FavorecidosFinais.csv",
    sep=";",
    encoding="latin1",
    low_memory=False,
)
df_favorecidos = pd.concat([df_fav_8, df_fav_9], ignore_index=True)

print(f"Total Empenhos consolidados: {len(df_empenho)} linhas.")
print(f"Total Pagamentos consolidados: {len(df_pagamento)} linhas.")
print(f"Total Favorecidos consolidados: {len(df_favorecidos)} linhas.")

# ==========================================
# 2. LIMPEZA E TRATAMENTO DOS DADOS
# ==========================================
print("\nRealizando a limpeza e tratamento...")

# Tratar valores ausentes (Nulos) em colunas de texto importantes
if "Tipo Documento" in df_empenho.columns:
  df_empenho["Tipo Documento"] = df_empenho["Tipo Documento"].fillna(
      "Não Informado"
  )
if "Tipo Documento" in df_pagamento.columns:
  df_pagamento["Tipo Documento"] = df_pagamento["Tipo Documento"].fillna(
      "Não Informado"
  )

# Padronizar formato de datas (Convertendo para o formato de data correto)
for df in (df_empenho, df_pagamento, df_favorecidos):
  if "Data Emissão" in df.columns:
    df["Data Emissão"] = pd.to_datetime(
        df["Data Emissão"], format="%d/%m/%Y", errors="coerce"
    )

# Limpar e converter a coluna de valores monetários para número (float)
if "Valor do Pagamento em R$" in df_favorecidos.columns:
  df_favorecidos["Valor_Numerico"] = limpar_moeda(
      df_favorecidos["Valor do Pagamento em R$"]
  )

# ==========================================
# 3. CRIAÇÃO DAS 2 COLUNAS DERIVADAS (Requisito)
# ==========================================
print("Criando as colunas derivadas...")

# Derivada 1: Extrair o Dia da Semana da data de emissão
if "Data Emissão" in df_empenho.columns:
  df_empenho["Dia_Semana"] = df_empenho["Data Emissão"].dt.day_name()

# Derivada 2: Classificação do tamanho do ID do Empenho (manipulação de string)
if "Código Empenho" in df_empenho.columns:
  df_empenho["Tamanho_Codigo_Empenho"] = (
      df_empenho["Código Empenho"].astype(str).apply(len)
  )

# ==========================================
# 4. SALVANDO OS ARQUIVOS TRATADOS
# ==========================================
df_empenho.to_csv(TRATADOS_DIR / "Empenhos_Tratado.csv", index=False)
df_pagamento.to_csv(TRATADOS_DIR / "Pagamentos_Tratado.csv", index=False)
df_favorecidos.to_csv(TRATADOS_DIR / "Favorecidos_Tratado.csv", index=False)

print(f"\nSucesso! Os dados dos dias 8 e 9 foram salvos em: {TRATADOS_DIR}")
