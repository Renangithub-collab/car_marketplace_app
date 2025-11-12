# rsc/inity.py

import pandas as pd
import plotly.express as px

def carregar_dados(caminho_csv='../data/vehicles_us.csv'):
    """Carrega o dataset de veículos."""
    return pd.read_csv(caminho_csv)

def grafico_histograma(df, coluna='odometer'):
    """Cria um histograma interativo."""
    fig = px.histogram(df, x=coluna, title=f'Histograma da coluna {coluna}')
    return fig

def grafico_dispersao(df, x='odometer', y='price'):
    """Cria um gráfico de dispersão."""
    fig = px.scatter(df, x=x, y=y, title=f'{y} vs {x}')
    return fig




