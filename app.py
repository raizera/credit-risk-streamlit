import streamlit as st
import pandas as pd
import plotly.express as px

# ======================
# Configuração da página
# ======================
st.set_page_config(
    page_title="Credit Risk Dashboard",
    layout="wide"
)

st.title("💳 Credit Risk Dashboard")
st.write("Análise exploratória interativa de risco de crédito")

# ======================
# Carregar dados
# ======================
@st.cache_data
def load_data():
    return pd.read_csv("credit_risk_dataset.csv")

df = load_data()

# ======================
# Sidebar - Filtros
# ======================
st.sidebar.header("⚙️ Filtros")

idade_min, idade_max = int(df.person_age.min()), int(df.person_age.max())
idade = st.sidebar.slider("Idade:", idade_min, idade_max, (idade_min, idade_max))

renda_min, renda_max = int(df.person_income.min()), int(df.person_income.max())
renda = st.sidebar.slider("Renda anual:", renda_min, renda_max, (renda_min, renda_max))

df_filtro = df[
    (df.person_age.between(idade[0], idade[1])) &
    (df.person_income.between(renda[0], renda[1]))
]

bins = [0, 0.1, 0.2, 0.3, 0.4, 1]
labels = ['0-10%', '10-20%', '20-30%', '30-40%', '40%+']

df['faixa_comprometimento'] = pd.cut(
    df['loan_percent_income'],
    bins=bins,
    labels=labels
)

# taxa de inadimplência por faixa
inad_por_faixa = (
    df.groupby('faixa_comprometimento')['loan_status']
    .mean()
    .reset_index(name='taxa_inadimplencia')
)

# ======================
# Escolha do gráfico
# ======================
grafico = st.sidebar.selectbox(
    "📊 Escolha o gráfico:",
    [
        "Intenção do Empréstimo",
        "Score por Grau do Empréstimo",
        "Tabela de Dados",
        "gráficoTeste01",
        "gráficoTeste02"
    ]
)

# ======================
# Gráficos dinâmicos
# ======================

if grafico == "Intenção do Empréstimo":
    fig = px.histogram(
        df_filtro,
        x="loan_intent",
        color="loan_status",
        barmode="group",
        title="Intenção do Empréstimo por Status"
    )
    st.plotly_chart(fig, use_container_width=True)

elif grafico == "Score por Grau do Empréstimo":
    fig = px.box(
        df_filtro,
        x="loan_grade",
        y="loan_int_rate",
        color="loan_status",
        title="Taxa de Juros por Grau do Empréstimo"
    )
    st.plotly_chart(fig, use_container_width=True)

elif grafico == "Tabela de Dados":
    st.subheader("📋 Dados filtrados")
    st.dataframe(df_filtro)
    
elif grafico == "gráficoTeste01":
    fig = px.histogram(
        df_filtro,
        x="loan_percent_income",
        color="loan_status",
        title="proporção % da renda anual comprometida com o empréstimo",
        labels={"person_age": "Idade", "person_income": "Renda"}
    )
    st.plotly_chart(fig, use_container_width=True)

elif grafico == "gráficoTeste02":
    fig = px.histogram(
        df_filtro,
        x="loan_percent_income",
        y="loan_status",
        color="loan_status",
        title="proporção % da renda anual comprometida com o empréstimo",
        labels={"person_age": "Idade", "loan_percent_income": "Proporção % da Renda"}
    )
    st.plotly_chart(fig, use_container_width=True)
