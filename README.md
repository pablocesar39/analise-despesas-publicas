# Análise de Despesas Públicas (EDA + Looker Studio)

Projeto de análise exploratória de dados e visualização interativa a partir de bases tratadas (`Empenhos_Tratado.csv`, `Pagamentos_Tratado.csv` e `Favorecidos_Tratado.csv`).

## Dashboard
* **Link:** [https://datastudio.google.com/reporting/1660c53a-9316-4533-847c-979a03e3e5cb]

## Principais Achados
* **Assimetria:** forte diferença entre média e mediana, indicando concentração em poucos valores altos.
* **Outliers:** picos relevantes acima do limite do IQR, com destaque para fundos de saúde e grandes transações.
* **Volume e documentos:** predominância de *Nota de Empenho* e variação entre 8 de janeiro (2.706 registos) e 9 de janeiro (1.372 registos).

## Ferramentas
* Python (`pandas`, `numpy`) e scripts em `src/` (`tratamento.py`, `analise_exploratoria.py`)
* Google Looker Studio

## Execução
```bash
pip install -r requirements.txt
python src/tratamento.py
python src/analise_exploratoria.py
