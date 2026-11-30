import pandas as pd
import numpy as np

from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "projeto final"
OUT_DIR = BASE_DIR / "tratados"
OUT_DIR.mkdir(parents=True, exist_ok=True)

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

print("Iniciando o carregamento e consolidação das bases (Dias 8 e 9)...")

# 1. Carregar os arquivos do dia 8 e do dia 9
# Empenho
df_emp_8 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260108_Despesas_Empenho.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_emp_9 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260109_Despesas_Empenho.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_empenho = pd.concat([df_emp_8, df_emp_9], ignore_index=True)

# Pagamento
df_pag_8 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260108_Despesas_Pagamento.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_pag_9 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260109_Despesas_Pagamento.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_pagamento = pd.concat([df_pag_8, df_pag_9], ignore_index=True)

# Favorecidos Finais
df_fav_8 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260108_Despesas_Pagamento_FavorecidosFinais.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_fav_9 = pd.read_csv('projeto_final/script/pyhton/projeto final/20260109_Despesas_Pagamento_FavorecidosFinais.csv',
                       sep=';', encoding='latin1', low_memory=False)
df_favorecidos = pd.concat([df_fav_8, df_fav_9], ignore_index=True)

print(f"Total Empenhos consolidados: {len(df_empenho)} linhas.")
print(f"Total Pagamentos consolidados: {len(df_pagamento)} linhas.")
print(f"Total Favorecidos consolidados: {len(df_favorecidos)} linhas.")

# ==========================================
# 2. LIMPEZA E TRATAMENTO DOS DADOS
# ==========================================
print("\nRealizando a limpeza e tratamento...")

# Tratar valores ausentes (Nulos) em colunas de texto importantes
df_empenho['Tipo Documento'] = df_empenho['Tipo Documento'].fillna(
    'Não Informado')
df_pagamento['Tipo Documento'] = df_pagamento['Tipo Documento'].fillna(
    'Não Informado')

# Padronizar formato de datas (Convertendo para o formato de data correto)
df_empenho['Data Emissão'] = pd.to_datetime(
    df_empenho['Data Emissão'], format='%d/%m/%Y', errors='coerce')
df_pagamento['Data Emissão'] = pd.to_datetime(
    df_pagamento['Data Emissão'], format='%d/%m/%Y', errors='coerce')
df_favorecidos['Data Emissão'] = pd.to_datetime(
    df_favorecidos['Data Emissão'], format='%d/%m/%Y', errors='coerce')

# Limpar e converter a coluna de valores monetários para número (float)
if 'Valor do Pagamento em R$' in df_favorecidos.columns:
    df_favorecidos['Valor_Numerico'] = (
        df_favorecidos['Valor do Pagamento em R$']
        .astype(str)
        .str.replace('.', '', regex=False)
        .str.replace(',', '.', regex=False)
        .astype(float)
    )

# ==========================================
# 3. CRIAÇÃO DAS 2 COLUNAS DERIVADAS (Requisito)
# ==========================================
print("Criando as colunas derivadas...")

# Derivada 1: Extrair o Dia da Semana da data de emissão
df_empenho['Dia_Semana'] = df_empenho['Data Emissão'].dt.day_name()

# Derivada 2: Classificação do tamanho do ID do Empenho (manipulação de string)
df_empenho['Tamanho_Codigo_Empenho'] = df_empenho['Código Empenho'].astype(
    str).apply(len)

# ==========================================
# 4. SALVANDO OS ARQUIVOS PRONTOS
# ==========================================
df_empenho.to_csv('Empenhos_Tratado.csv', index=False)
df_pagamento.to_csv('Pagamentos_Tratado.csv', index=False)
df_favorecidos.to_csv('Favorecidos_Tratado.csv', index=False)

print("\nSucesso! Os dados dos dias 8 e 9 foram unidos, tratados e salvos.")
