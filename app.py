import streamlit as st
from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import top_paises, bottom_paises, dados_brasil, classificar_paises
from src.plots import grafico_top10, grafico_brasil, grafico_correlacao,  grafico_heatmap, mapa_felicidade, grafico_fatores_felicidade, grafico_fatores_brasil, grafico_comparacao_fatores, grafico_apoio_vs_felicidade

# ======================
# TÍTULO
# ======================
st.title("🌍 Análise da Felicidade Mundial")

# ======================
# DADOS
# ======================
df = load_data("data/happiness.csv")
df = clean_data(df)
df = classificar_paises(df)

# ======================
# FILTRO DE ANO
# ======================
ano = st.slider("Selecione o ano", int(2019), int(df['ano'].max()), 2020)

df_ano = df[df['ano'] == ano]

# ======================
# MÉTRICAS
# ======================
col1, col2, col3 = st.columns(3)

media = df_ano['felicidade'].mean()
top1 = df_ano.sort_values(by='felicidade', ascending=False).iloc[0]
bottom1 = df_ano.sort_values(by='felicidade').iloc[0]

col1.metric("🌍 Média mundial", f"{media:.2f}")
col2.metric("🏆 País mais feliz", top1['pais'], f"{top1['felicidade']:.2f}")
col3.metric("📉 País menos feliz", bottom1['pais'], f"{bottom1['felicidade']:.2f}")

# ======================
# TOP 10
# ======================
st.header("🏆 Países mais felizes")
top10 = top_paises(df, ano)
st.pyplot(grafico_top10(top10))

# ======================
# PIORES
# ======================
st.header("📉 Países menos felizes")
bottom10 = bottom_paises(df, ano)
st.dataframe(bottom10)

# ======================
# CORRELAÇÕES
# ======================
st.header("📊 PIB vs Felicidade")
st.pyplot(grafico_correlacao(df))

st.header("🌍 Apoio Social e Felicidade")
st.pyplot(grafico_apoio_vs_felicidade(df))

# ======================
# HEATMAP
# ======================
st.header("🔥 Correlação entre variáveis")
st.pyplot(grafico_heatmap(df))

# ======================
# FATORES TOP 10
# ======================
st.header("🧩 Fatores da felicidade (Top 10)")
st.pyplot(grafico_fatores_felicidade(top10))

# ======================
# MAPA
# ======================
st.header("🌍 Mapa Mundial da Felicidade")
st.plotly_chart(mapa_felicidade(df, ano))

# ======================
# 🔥 NOVO: FILTRO POR PAÍS
# ======================
st.header("🔎 Análise por País")

pais = st.selectbox(
    "Selecione um país",
    sorted(df['pais'].unique())
)

df_pais = df[df['pais'] == pais]

# GRÁFICO DO PAÍS
st.subheader(f"📈 Evolução da Felicidade - {pais}")
st.pyplot(grafico_brasil(df_pais))  # reutilizando sua função

# MÉTRICAS DO PAÍS
st.subheader("📊 Estatísticas do país")

col1, col2, col3 = st.columns(3)

col1.metric("Média", f"{df_pais['felicidade'].mean():.2f}")
col2.metric("Máximo", f"{df_pais['felicidade'].max():.2f}")
col3.metric("Mínimo", f"{df_pais['felicidade'].min():.2f}")

# ======================
# (OPCIONAL) BRASIL FIXO
# ======================
st.header("🇧🇷 Evolução da Felicidade - Brasil")
brasil = dados_brasil(df)
st.pyplot(grafico_brasil(brasil))

st.header("🇧🇷 Fatores da Felicidade - Brasil")
st.pyplot(grafico_fatores_brasil(df))

# ======================
# COMPARAÇÃO
# ======================
st.header("🌍 Comparação de Fatores de Felicidade")
st.pyplot(grafico_comparacao_fatores(df, ano))