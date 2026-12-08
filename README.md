# Módulo 9 – Python: Scripting (EBAC)

Scripts que extraem a taxa CDI da API do Banco Central (série 4392) e geram um gráfico com os dados.

| Arquivo | O que faz |
| --- | --- |
| `extracao.py` | Busca a taxa CDI e grava 10 registros em `taxa-cdi.csv` |
| `visualizacao.py` | Lê `taxa-cdi.csv` e salva o gráfico em `<nome>.png` |
| `analise.py` | Combina os dois scripts em funções (PEP 8) |
| `Profissao_Analista_de_dados_M9_Exercicio.ipynb` | Notebook do exercício com o código |

## Como rodar

```shell
pip install pandas seaborn requests
python analise.py taxa-cdi
```

Saída: `taxa-cdi.csv` e `taxa-cdi.png`.
