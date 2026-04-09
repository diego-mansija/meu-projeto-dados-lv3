import streamlit as st
import pandas as pd
import requests
from streamlit_autorefresh import st_autorefresh

# Configuração de Atualização Automática (cada 5 minutos para fretes)
st_autorefresh(interval=300000, key="logistics_update")

st.set_page_config(page_title="Logística Dashboard v3", layout="wide")

# Função para buscar dados externos (Ex: Preço do Dólar para impacto no Diesel)
@st.cache_data(ttl=3600) # Cache de 1 hora
def get_fuel_factor():
    try:
        url = f"https://api.hgbrasil.com/finance?key={st.secrets['hg_api_key']}"
        response = requests.get(url)
        dados = response.json()
        # Usamos a variação do dólar como um simulador de custo de combustível
        return dados['results']['currencies']['USD']['buy']
    except:
        return 5.0  # Valor fallback caso a API falhe

# Carregamento de dados locais com fator de correção dinâmico
def load_logistics_data():
    df = pd.read_csv('./data/pedidos.csv') # Seu CSV de base
    fator_diesel = get_fuel_factor()
    
    # Criamos uma coluna de custo de frete calculada na hora
    # Ex: R$ 2.50 por km * fator de variação
    df['Custo_Frete'] = df['Distancia_KM'] * 2.5 * (fator_diesel / 5)
    return df, fator_diesel

# Interface
st.title("Monitoramento de Fretes e Entregas")

df, cotacao = load_logistics_data()

col1, col2, col3 = st.columns(3)
col1.metric("Fator de Câmbio (Diesel Base)", f"R$ {cotacao:.2f}")
col2.metric("Total de Entregas", len(df))
col3.metric("Custo Total Estimado", f"R$ {df['Custo_Frete'].sum():,.2f}")

# Exibindo o mapa de entregas (Funcionalidade nativa do Streamlit)
st.subheader("Geolocalização das Entregas")

# O DF precisa ter colunas 'lat' e 'lon'
st.map(df)

st.subheader("Detalhamento de Custos por Rota")
st.dataframe(df[['PedidoID', 'Destino', 'Distancia_KM', 'Custo_Frete']])