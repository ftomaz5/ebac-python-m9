"""Extrai a taxa CDI do site do Banco Central e gera um gráfico com os dados.

Uso:
    python analise.py <nome-do-grafico>
"""

import json
import os
import time
from datetime import datetime
from random import random
from sys import argv
from typing import Optional

import pandas as pd
import requests
import seaborn as sns

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'
ARQUIVO_CSV = './taxa-cdi.csv'
QUANTIDADE_DE_EXTRACOES = 10


def extrair_taxa_cdi() -> Optional[float]:
    """Busca o valor mais recente da taxa CDI na API do BCB."""
    try:
        response = requests.get(url=URL)
        response.raise_for_status()
    except requests.HTTPError:
        print('Dado não encontrado, continuando.')
        return None
    except Exception as exc:
        print('Erro, parando a execução.')
        raise exc
    else:
        return float(json.loads(response.text)[-1]['valor'])


def salvar_taxa_cdi(taxa: float) -> None:
    """Salva data, hora e taxa no arquivo csv, criando o cabeçalho se preciso."""
    data_e_hora = datetime.now()
    data = datetime.strftime(data_e_hora, '%Y/%m/%d')
    hora = datetime.strftime(data_e_hora, '%H:%M:%S')

    if not os.path.exists(ARQUIVO_CSV):
        with open(file=ARQUIVO_CSV, mode='w', encoding='utf8') as fp:
            fp.write('data,hora,taxa\n')

    with open(file=ARQUIVO_CSV, mode='a', encoding='utf8') as fp:
        fp.write(f'{data},{hora},{taxa}\n')


def gerar_base_de_dados() -> None:
    """Executa a extração várias vezes para gerar a base de dados."""
    taxa = extrair_taxa_cdi()

    for _ in range(QUANTIDADE_DE_EXTRACOES):
        if taxa is not None:
            salvar_taxa_cdi(taxa=taxa + (random() - 0.5))
        time.sleep(1)

    print('Sucesso')


def gerar_grafico(nome_grafico: str) -> None:
    """Lê o arquivo csv e salva o gráfico da taxa CDI no formato png."""
    df = pd.read_csv(ARQUIVO_CSV)

    grafico = sns.lineplot(x=df['hora'], y=df['taxa'])
    grafico.set_xticks(range(len(df['hora'])))
    grafico.set_xticklabels(labels=df['hora'], rotation=90)
    grafico.get_figure().savefig(f'{nome_grafico}.png', bbox_inches='tight', dpi=80)


def main() -> None:
    if len(argv) < 2:
        print('Informe o nome do gráfico: python analise.py <nome-do-grafico>')
        return

    gerar_base_de_dados()
    gerar_grafico(nome_grafico=argv[1])


if __name__ == '__main__':
    main()
