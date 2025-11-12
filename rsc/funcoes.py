# Importa a biblioteca pandas para manipulação de dados
import pandas as pd

# ---------------------------------------------
# Função para carregar os dados de um arquivo CSV
# ---------------------------------------------
def carregar_dados(caminho):
    """
    Lê um arquivo CSV e retorna um DataFrame com os dados.
    
    Parâmetros:
        caminho (str): caminho do arquivo CSV.
    
    Retorna:
        df (DataFrame): dados carregados no formato pandas.
    """
    df = pd.read_csv(caminho)  # Lê o arquivo CSV e armazena em um DataFrame
    return df  # Retorna o DataFrame


# ---------------------------------------------
# Função para criar um histograma
# ---------------------------------------------
def criar_histograma(df, coluna):
    """
    Cria um histograma para visualizar a distribuição dos valores de uma coluna.
    
    Parâmetros:
        df (DataFrame): conjunto de dados.
        coluna (str): nome da coluna que será usada no histograma.
    """
    import matplotlib.pyplot as plt  # Importa o matplotlib dentro da função (boa prática em Streamlit)
    
    plt.figure(figsize=(8, 5))  # Define o tamanho do gráfico
    plt.hist(df[coluna], bins=30, color='skyblue', edgecolor='black')  # Cria o histograma
    plt.title(f"Histograma de {coluna}")  # Título do gráfico
    plt.xlabel(coluna)  # Rótulo do eixo X
    plt.ylabel("Frequência")  # Rótulo do eixo Y
    plt.show()  # Exibe o gráfico


# ---------------------------------------------
# Função para criar um gráfico de dispersão
# ---------------------------------------------
def criar_dispersao(df, x, y):
    """
    Cria um gráfico de dispersão mostrando a relação entre duas variáveis.
    
    Parâmetros:
        df (DataFrame): conjunto de dados.
        x (str): nome da coluna para o eixo X.
        y (str): nome da coluna para o eixo Y.
    """
    import matplotlib.pyplot as plt  # Importa dentro da função para evitar carregamento desnecessário
    
    plt.figure(figsize=(8, 5))  # Define o tamanho do gráfico
    plt.scatter(df[x], df[y], alpha=0.6)  # Cria o gráfico de dispersão com transparência nos pontos
    plt.title(f"{x} vs {y}")  # Título do gráfico
    plt.xlabel(x)  # Rótulo do eixo X
    plt.ylabel(y)  # Rótulo do eixo Y
    plt.show()  # Exibe o gráfico


# ---------------------------------------------
# (Repetição desnecessária de carregar_dados)
# ---------------------------------------------
# Abaixo há uma duplicação da função 'carregar_dados'.
# Ela faz exatamente o mesmo que a função anterior, portanto pode ser removida.
import pandas as pd

def carregar_dados(caminho):
    df = pd.read_csv(caminho)
    return df


   

