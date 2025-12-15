import os
import sys
import streamlit as st

# garante acesso à pasta raiz
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from rsc.funcoes import carregar_dados, criar_histograma

st.set_page_config(page_title="Car Marketplace", layout="centered")

st.title("🚗 Análise de Anúncios de Carros")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "vehicles_us.csv")

car_data = carregar_dados(DATA_PATH)

st.write("### Visualização inicial dos dados")
st.dataframe(car_data.head())

if st.checkbox("Mostrar histograma do odômetro"):
    fig = criar_histograma(car_data, "odometer")
    st.pyplot(fig)
