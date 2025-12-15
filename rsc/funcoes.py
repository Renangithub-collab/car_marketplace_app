import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho):
    return pd.read_csv(caminho)


def criar_histograma(df, coluna):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df[coluna].dropna(), bins=30)
    ax.set_title(f"Histograma de {coluna}")
    ax.set_xlabel(coluna)
    ax.set_ylabel("Frequência")
    return fig
