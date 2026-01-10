import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

st.set_page_config(page_title="BTC Monitor", layout="wide")

# Título
st.title("🎯 Dashboard BTC - Projeto Engenharia de Dados")
st.markdown("Pipeline: Docker + Airflow + Python + APIs")

# Lê dados
csv_path = "../dados/btc_prices.csv"  # Ajuste conforme sua estrutura
if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Métricas
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Preço Atual", f"${df['price'].iloc[-1]:,.2f}")
    with col2:
        variacao = ((df['price'].iloc[-1] - df['price'].iloc[-2]) / df['price'].iloc[-2]) * 100
        st.metric("Variação", f"{variacao:.2f}%", delta=f"{variacao:.2f}%")
    with col3:
        st.metric("Mínimo 24h", f"${df['price'].min():,.2f}")
    with col4:
        st.metric("Máximo 24h", f"${df['price'].max():,.2f}")
    
    # Gráficos
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.line(df, x='timestamp', y='price', 
                      title='Evolução do Preço do BTC')
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        df['hora'] = df['timestamp'].dt.hour
        avg_by_hour = df.groupby('hora')['price'].mean().reset_index()
        fig2 = px.bar(avg_by_hour, x='hora', y='price',
                     title='Preço Médio por Hora')
        st.plotly_chart(fig2, use_container_width=True)
    
    # Tabela
    st.subheader("Últimos Registros")
    st.dataframe(df.tail(10).sort_values('timestamp', ascending=False))
    
    # Estatísticas
    with st.expander("📊 Estatísticas Detalhadas"):
        st.write(f"Total de registros: {len(df)}")
        st.write(f"Período: {df['timestamp'].min()} até {df['timestamp'].max()}")
        st.write(f"Preço médio: ${df['price'].mean():,.2f}")
        st.write(f"Volatilidade (desvio padrão): ${df['price'].std():,.2f}")
        
else:
    st.warning("Aguardando dados... O CSV ainda não foi gerado.")
    st.info("Execute a DAG 'btc_price_monitor' no Airflow primeiro.")

# Footer
st.markdown("---")
st.caption("Projeto desenvolvido para demonstração de habilidades em Engenharia de Dados")