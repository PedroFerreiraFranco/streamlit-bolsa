import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Configuração da página
st.set_page_config(page_title="Dashboard VIX", layout="wide")

st.title("📊 Análise do Índice VIX (Volatility Index)")
st.write("Dados carregados diretamente do Google Drive.")

# --- 1. Carregamento dos Dados ---
@st.cache_data
def carregar_dados_do_drive():
    # Seu link transformado para download direto
    file_id = '1QXZOsjUrxAvux2qUcJVJ3xhyahA-OqfJ'
    url = f'https://drive.google.com/uc?id={file_id}'
    
    try:
        df = pd.read_csv(url)
        return df
    except Exception as e:
        st.error(f"Erro ao carregar arquivo: {e}")
        return pd.DataFrame()

df_raw = carregar_dados_do_drive()

if not df_raw.empty:
    # --- 2. Tratamento de Dados (Réplica do seu Notebook) ---
    with st.spinner('Processando dados...'):
        # Copia para não alterar o original no cache
        df = df_raw.copy()

        # Conversão de Data
        df['Date'] = pd.to_datetime(df['Date'])
        
        # Limpeza da coluna Change % (Remove % e converte para float)
        if 'Change %' in df.columns:
            df['Change %'] = df['Change %'].astype(str).str.replace('%', '', regex=False)
            df['Change %'] = pd.to_numeric(df['Change %'], errors='coerce')

        # Ordenar por data para o gráfico ficar correto
        df = df.sort_values('Date')

    # --- 3. Visualização ---
    
    # Checkbox para ver a tabela de dados
    if st.checkbox("Mostrar Tabela de Dados"):
        st.dataframe(df.head(10))

    # Gráfico de Linha (Price)
    st.subheader("Evolução do Preço (Price)")
    
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Price', ax=ax, color='#2980b9')
    
    ax.set_title('Histórico do Índice VIX')
    ax.set_xlabel('Data')
    ax.set_ylabel('Preço')
    ax.grid(True, linestyle='--', alpha=0.5)
    
    # Exibe o gráfico no Streamlit
    st.pyplot(fig)

    # Gráfico de Variação (%) - Opcional, já que limpamos a coluna
    if 'Change %' in df.columns:
        st.subheader("Variação Diária (%)")
        fig2, ax2 = plt.subplots(figsize=(12, 4))
        sns.lineplot(data=df, x='Date', y='Change %', ax=ax2, color='#e74c3c', linewidth=0.8)
        ax2.axhline(0, color='black', linewidth=1) # Linha zero
        st.pyplot(fig2)

else:
    st.warning("Não foi possível carregar os dados. Verifique se o arquivo no Drive continua público.")