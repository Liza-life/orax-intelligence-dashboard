import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="ORAX Intelligence Platform",
    page_icon="🚀",
    layout="wide"
)

# =========================
# STYLE
# =========================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #050816 0%, #0b1020 45%, #111827 100%);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #070b18;
}

h1, h2, h3 {
    color: #f8fafc;
}

.card {
    background: rgba(17, 24, 39, 0.88);
    border: 1px solid rgba(148, 163, 184, 0.18);
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 0 24px rgba(0,0,0,0.25);
}

.metric-card {
    background: linear-gradient(145deg, #111827, #0f172a);
    border: 1px solid rgba(245, 158, 11, 0.25);
    padding: 18px;
    border-radius: 16px;
}

.big-number {
    font-size: 30px;
    font-weight: 800;
    color: #fbbf24;
}

.small-label {
    color: #cbd5e1;
    font-size: 14px;
}

.status-ok {
    color: #22c55e;
    font-weight: 700;
}

.status-alert {
    color: #f97316;
    font-weight: 700;
}

.status-critical {
    color: #ef4444;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# =========================
# DATA
# =========================
np.random.seed(42)

climate_df = pd.DataFrame({
    "Região": ["São Paulo", "Minas Gerais", "Bahia", "Paraná", "Rio Grande do Sul", "Goiás", "Mato Grosso"],
    "Temperatura Média (°C)": np.random.randint(21, 38, 7),
    "Umidade (%)": np.random.randint(35, 88, 7),
    "Radiação Solar": np.random.randint(500, 1100, 7),
    "Índice de Seca": np.random.randint(20, 95, 7),
    "Risco Climático": np.random.randint(15, 98, 7)
})

solar_df = pd.DataFrame({
    "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"],
    "Manchas Solares": np.random.randint(40, 180, 12),
    "Tempestades Geomagnéticas": np.random.randint(1, 12, 12),
    "Fluxo Solar": np.random.randint(90, 240, 12),
    "Risco Tecnológico": np.random.randint(10, 90, 12)
})

space_df = pd.DataFrame({
    "Objeto": ["Kepler-452b", "TRAPPIST-1e", "Proxima b", "Sagittarius A*", "M87*", "Andromeda", "TON 618"],
    "Tipo": ["Exoplaneta", "Exoplaneta", "Exoplaneta", "Buraco Negro", "Buraco Negro", "Galáxia", "Buraco Negro"],
    "Distância (anos-luz)": [1400, 40, 4.2, 27000, 55000000, 2500000, 10400000000],
    "Índice Científico": [82, 91, 76, 96, 94, 87, 99],
    "Potencial de Pesquisa": [88, 95, 81, 98, 93, 85, 100]
})

georisk_df = pd.DataFrame({
    "Área": ["Zona Norte", "Zona Sul", "Litoral", "Interior", "Região Serrana", "Centro Urbano"],
    "Risco de Enchente": np.random.randint(10, 95, 6),
    "Risco de Calor Extremo": np.random.randint(15, 98, 6),
    "Risco de Instabilidade": np.random.randint(5, 90, 6),
    "Índice GeoRisk": np.random.randint(20, 100, 6)
})

# =========================
# SIDEBAR
# =========================
st.sidebar.title("🚀 ORAX")
page = st.sidebar.radio(
    "Selecione o módulo:",
    [
        "Visão Geral",
        "ORAX Climate Intelligence",
        "ORAX Space Trends",
        "ORAX GeoRisk",
        "Insight Executivo"
    ]
)

# =========================
# HEADER
# =========================
st.title("🚀 ORAX Intelligence Platform")
st.markdown("### Inteligência científica baseada em dados climáticos, espaciais e georriscos.")

# =========================
# VISÃO GERAL
# =========================
if page == "Visão Geral":
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-label">Risco Climático Médio</div>
            <div class="big-number">{climate_df["Risco Climático"].mean():.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-label">Atividade Solar Média</div>
            <div class="big-number">{solar_df["Manchas Solares"].mean():.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-label">Objetos Espaciais</div>
            <div class="big-number">{len(space_df)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-label">GeoRisk Médio</div>
            <div class="big-number">{georisk_df["Índice GeoRisk"].mean():.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    col_a, col_b = st.columns(2)

    with col_a:
        fig = px.bar(
            climate_df,
            x="Região",
            y="Risco Climático",
            title="Risco Climático por Região",
            color="Risco Climático",
            color_continuous_scale="Oranges"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        fig = px.line(
            solar_df,
            x="Mês",
            y="Manchas Solares",
            title="Evolução da Atividade Solar",
            markers=True
        )
        st.plotly_chart(fig, use_container_width=True)

# =========================
# CLIMATE
# =========================
elif page == "ORAX Climate Intelligence":
    st.header("🌎 ORAX Climate Intelligence")
    st.markdown("Monitoramento de padrões climáticos, radiação solar, seca e risco ambiental.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Temperatura Média", f"{climate_df['Temperatura Média (°C)'].mean():.1f}°C")
    col2.metric("Umidade Média", f"{climate_df['Umidade (%)'].mean():.0f}%")
    col3.metric("Radiação Média", f"{climate_df['Radiação Solar'].mean():.0f}")
    col4.metric("Risco Médio", f"{climate_df['Risco Climático'].mean():.0f}")

    fig1 = px.bar(
        climate_df,
        x="Região",
        y="Risco Climático",
        color="Risco Climático",
        title="Risco Climático por Região",
        color_continuous_scale="Reds"
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        climate_df,
        x="Temperatura Média (°C)",
        y="Índice de Seca",
        size="Radiação Solar",
        color="Região",
        title="Relação entre Temperatura, Seca e Radiação Solar"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(climate_df, use_container_width=True)

# =========================
# SPACE TRENDS
# =========================
elif page == "ORAX Space Trends":
    st.header("☀️ ORAX Space Trends")
    st.markdown("Análise de atividade solar, tempestades geomagnéticas e objetos espaciais relevantes.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Média de Manchas Solares", f"{solar_df['Manchas Solares'].mean():.0f}")
    col2.metric("Tempestades no Ano", f"{solar_df['Tempestades Geomagnéticas'].sum()}")
    col3.metric("Risco Tecnológico Médio", f"{solar_df['Risco Tecnológico'].mean():.0f}")

    fig1 = px.line(
        solar_df,
        x="Mês",
        y=["Manchas Solares", "Fluxo Solar"],
        title="Atividade Solar ao Longo do Ano",
        markers=True
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.bar(
        solar_df,
        x="Mês",
        y="Tempestades Geomagnéticas",
        color="Risco Tecnológico",
        title="Tempestades Geomagnéticas e Risco Tecnológico",
        color_continuous_scale="Plasma"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("🪐 Objetos Espaciais Monitorados")

    fig3 = px.scatter(
        space_df,
        x="Índice Científico",
        y="Potencial de Pesquisa",
        size="Potencial de Pesquisa",
        color="Tipo",
        hover_name="Objeto",
        title="Potencial Científico dos Objetos Espaciais"
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.dataframe(space_df, use_container_width=True)

# =========================
# GEORISK
# =========================
elif page == "ORAX GeoRisk":
    st.header("🛰️ ORAX GeoRisk")
    st.markdown("Análise de risco territorial com base em variáveis ambientais e espaciais.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("GeoRisk Médio", f"{georisk_df['Índice GeoRisk'].mean():.0f}")
    col2.metric("Maior Enchente", f"{georisk_df['Risco de Enchente'].max()}")
    col3.metric("Maior Calor Extremo", f"{georisk_df['Risco de Calor Extremo'].max()}")
    col4.metric("Maior Instabilidade", f"{georisk_df['Risco de Instabilidade'].max()}")

    fig1 = px.bar(
        georisk_df,
        x="Área",
        y="Índice GeoRisk",
        color="Índice GeoRisk",
        title="Índice GeoRisk por Área",
        color_continuous_scale="Reds"
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.line(
        georisk_df,
        x="Área",
        y=["Risco de Enchente", "Risco de Calor Extremo", "Risco de Instabilidade"],
        title="Comparativo de Riscos por Área",
        markers=True
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(georisk_df, use_container_width=True)

# =========================
# INSIGHT EXECUTIVO
# =========================
elif page == "Insight Executivo":
    st.header("🧠 Insight Executivo ORAX")

    clima_top = climate_df.sort_values("Risco Climático", ascending=False).iloc[0]
    solar_top = solar_df.sort_values("Risco Tecnológico", ascending=False).iloc[0]
    geo_top = georisk_df.sort_values("Índice GeoRisk", ascending=False).iloc[0]
    space_top = space_df.sort_values("Potencial de Pesquisa", ascending=False).iloc[0]

    st.markdown(f"""
    <div class="card">
        <h3>Resumo Inteligente da Plataforma</h3>
        <p>
        A análise integrada da ORAX indica que a região com maior risco climático é 
        <b>{clima_top["Região"]}</b>, com índice de risco de 
        <b>{clima_top["Risco Climático"]}</b>.
        </p>

        <p>
        No módulo espacial, o mês com maior risco tecnológico relacionado à atividade solar é 
        <b>{solar_top["Mês"]}</b>, com índice de 
        <b>{solar_top["Risco Tecnológico"]}</b>.
        </p>

        <p>
        No módulo GeoRisk, a área mais crítica é 
        <b>{geo_top["Área"]}</b>, com índice geral de 
        <b>{geo_top["Índice GeoRisk"]}</b>.
        </p>

        <p>
        Entre os objetos espaciais monitorados, o maior potencial de pesquisa está em 
        <b>{space_top["Objeto"]}</b>, classificado como 
        <b>{space_top["Tipo"]}</b>.
        </p>

        <h4>Recomendação ORAX</h4>
        <p>
        Priorizar monitoramento preventivo nas regiões de maior risco climático e geográfico,
        acompanhar períodos de alta atividade solar e manter os objetos espaciais de maior
        potencial científico como foco de pesquisa e divulgação.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Classificação Geral")
    score_final = (
        climate_df["Risco Climático"].mean()
        + solar_df["Risco Tecnológico"].mean()
        + georisk_df["Índice GeoRisk"].mean()
    ) / 3

    if score_final < 40:
        st.success(f"🟢 Risco geral baixo: {score_final:.0f}")
    elif score_final < 70:
        st.warning(f"🟠 Risco geral moderado: {score_final:.0f}")
    else:
        st.error(f"🔴 Risco geral elevado: {score_final:.0f}")