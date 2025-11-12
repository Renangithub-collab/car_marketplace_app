# Importação das bibliotecas necessárias
import streamlit as st              # Para criar o aplicativo web interativo
import plotly.express as px         # Para criar gráficos interativos
from rsc.funcoes import carregar_dados, grafico_histograma, grafico_boxplot  # Funções personalizadas

# Configuração da página do Streamlit
st.set_page_config(page_title="Car Marketplace", layout="centered")

# Título do aplicativo
st.title("🚗 Análise de Anúncios de Carros")

# -------------------------------
# CARREGAMENTO DOS DADOS
# -------------------------------
# A função 'carregar_dados' busca o arquivo CSV e o armazena em um DataFrame
car_data = carregar_dados('data/vehicles_us.csv')

# Mostra uma amostra dos dados carregados (as primeiras linhas)
st.write("### Visualização inicial dos dados")
st.dataframe(car_data.head())

# -------------------------------
# HISTOGRAMA DO ODÔMETRO
# -------------------------------
# Exibe um checkbox para o usuário decidir se quer ver o histograma
if st.checkbox('Mostrar histograma do odômetro'):
    st.write('Histograma do odômetro dos carros')
    
    # Chama a função person

