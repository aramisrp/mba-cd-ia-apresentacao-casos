"""
Aplicação Streamlit para monitoramento em tempo real de Ouvidoria/SAC com NLP.
"""

import json
import random
import time
from datetime import datetime
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

# Importa o classificador NLP local
from model import ClassificadorOuvidoria, gerar_minuta_acordo

# Configuração da página do Streamlit
st.set_page_config(
    page_title="Painel de Ouvidoria em Tempo Real - IDP",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Constantes de Cores do IDP (Regra do AGENTS.md)
COR_NAVY = "#002D62"
COR_CRIMSON = "#D62728"
COR_LIGHT = "#E6F2FF"
COR_CHARCOAL = "#1A1A1A"
COR_MUTED = "#666666"

# Injeta CSS Customizado para Identidade Visual do IDP
st.markdown(
    f"""
    <style>
        .main {{
            background-color: #F8F9FA;
        }}
        h1, h2, h3 {{
            color: {COR_NAVY} !important;
            font-family: 'Outfit', 'Segoe UI', sans-serif;
            font-weight: 700;
        }}
        .stButton>button {{
            background-color: {COR_NAVY};
            color: white;
            border-radius: 6px;
            border: none;
            padding: 0.5rem 1rem;
            transition: all 0.3s ease;
        }}
        .stButton>button:hover {{
            background-color: {COR_CRIMSON};
            color: white;
        }}
        .stMetric {{
            background-color: white;
            padding: 1rem;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            border-left: 5px solid {COR_NAVY};
        }}
        .alert-card {{
            border-left: 5px solid {COR_CRIMSON} !important;
        }}
        .kpi-title {{
            font-size: 0.85rem;
            color: {COR_MUTED};
            font-weight: 600;
            text-transform: uppercase;
        }}
        .kpi-value {{
            font-size: 1.8rem;
            color: {COR_NAVY};
            font-weight: 700;
        }}
        .alert-value {{
            color: {COR_CRIMSON};
        }}
        .complaint-box {{
            background-color: white;
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 0.8rem;
            border: 1px solid #E9ECEF;
            box-shadow: 0 1px 3px rgba(0,0,0,0.02);
        }}
        .badge-red {{
            background-color: {COR_CRIMSON};
            color: white;
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: bold;
        }}
        .badge-gray {{
            background-color: #E9ECEF;
            color: {COR_CHARCOAL};
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: bold;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_classificador() -> ClassificadorOuvidoria:
    """Retorna a instância cached do classificador NLP."""
    return ClassificadorOuvidoria()


@st.cache_data
def carregar_dados_simulados() -> list[dict]:
    """Carrega as reclamações do arquivo JSON de dados."""
    caminho_dados = Path(__file__).parent.parent / "dados" / "brutos" / "reclamacoes_simuladas.json"
    try:
        with open(caminho_dados, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback de dados caso o arquivo não seja encontrado
        return [
            {
                "id": 101,
                "data_hora": datetime.now().isoformat(),
                "texto": "Estou indignado com a cobrança abusiva e indevida! Vou acionar o Procon.",
                "categoria": "Financeiro",
                "orgao": "Geral",
            }
        ]


# Inicialização dos estados da sessão
if "processed_complaints" not in st.session_state:
    # Começa com 3 reclamações iniciais processadas
    classificador = get_classificador()
    dados_iniciais = carregar_dados_simulados()[:3]
    processadas = []
    for item in dados_iniciais:
        analise = classificador.analisar_texto(item["texto"])
        processadas.append(
            {
                "id": item["id"],
                "data_hora": item["data_hora"],
                "texto": item["texto"],
                "categoria": item["categoria"],
                "orgao": item["orgao"],
                "sentimento": analise["sentimento"],
                "risco_juridico": analise["risco_juridico"],
                "palavras_chave": analise["palavras_chave"],
                "status": "Pendente",
            }
        )
    st.session_state["processed_complaints"] = processadas

if "auto_simulate" not in st.session_state:
    st.session_state["auto_simulate"] = False

# Instancia classificador e carrega base de dados completa
classificador = get_classificador()
reclamacoes_todas = carregar_dados_simulados()


def adicionar_nova_reclamacao() -> None:
    """Seleciona uma reclamação aleatória da base e insere no fluxo processado."""
    item = random.choice(reclamacoes_todas)
    # Gera um ID único incremental baseado no maior ID existente
    max_id = (
        max([x["id"] for x in st.session_state["processed_complaints"]])
        if st.session_state["processed_complaints"]
        else 0
    )
    analise = classificador.analisar_texto(item["texto"])

    nova_reclamacao = {
        "id": max_id + 1,
        "data_hora": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "texto": item["texto"],
        "categoria": item["categoria"],
        "orgao": item["orgao"],
        "sentimento": analise["sentimento"],
        "risco_juridico": analise["risco_juridico"],
        "palavras_chave": analise["palavras_chave"],
        "status": "Pendente",
    }

    # Insere no início da lista para aparecer primeiro no feed
    st.session_state["processed_complaints"].insert(0, nova_reclamacao)


# Cabeçalho da Aplicação
col_logo, col_titulo = st.columns([1, 6])
with col_titulo:
    st.title("Painel de Triagem em Tempo Real - Ouvidorias Públicas")
    st.markdown("*Showcase Didático - MBA em Inteligência Artificial e Ciência de Dados (IDP)*")

# Sidebar de Controles e Simulação
with st.sidebar:
    st.image(
        Path(__file__).parent / "figuras" / "logo_idp_colorido.png",
        width=150,
    )
    st.markdown("---")
    st.markdown("### 🛠️ Controles de Simulação")
    st.markdown(
        "Use os controles abaixo para simular a chegada de novas reclamações de cidadãos em tempo real."
    )

    if st.button("➕ Simular Nova Mensagem"):
        adicionar_nova_reclamacao()
        st.success("Nova reclamação recebida no fluxo!")

    st.markdown("---")
    st.markdown("### 🤖 Configurações da IA (NLP)")
    status_ia = (
        "Ativa (HuggingFace)" if classificador.is_ia_loaded else "Ativa (Fallback Heurístico)"
    )
    st.info(f"**Motor de NLP:** {status_ia}")

    # Explicação do Limiar
    limiar = st.slider("Threshold de Alerta Vermelho (%)", 70, 95, 90)
    st.markdown(
        f"<small>Mensagens com risco jurídico acima de <b>{limiar}%</b> serão marcadas automaticamente como <b>Alerta Vermelho</b> para contato proativo.</small>",
        unsafe_allow_html=True,
    )

    st.markdown("---")
    if st.button("🧹 Resetar Painel"):
        st.session_state["processed_complaints"] = st.session_state["processed_complaints"][:3]
        st.rerun()

# Organiza Dados Atuais da Sessão
df_atual = pd.DataFrame(st.session_state["processed_complaints"])

# 1. Indicadores Chave (KPIs)
st.markdown("### 📊 Visão Geral da Operação")
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

total_msgs = len(df_atual)
alertas_criticos = len(df_atual[df_atual["risco_juridico"] >= limiar])
negativas_pct = (
    len(df_atual[df_atual["sentimento"] == "Negativo"]) / total_msgs * 100 if total_msgs > 0 else 0
)
casos_resolvidos = len(df_atual[df_atual["status"] != "Pendente"])

with kpi_col1:
    st.markdown(
        f"""
        <div class="stMetric">
            <div class="kpi-title">Total Processado</div>
            <div class="kpi-value">{total_msgs}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with kpi_col2:
    st.markdown(
        f"""
        <div class="stMetric alert-card">
            <div class="kpi-title" style="color: {COR_CRIMSON};">Alertas Vermelhos</div>
            <div class="kpi-value alert-value">{alertas_criticos}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with kpi_col3:
    st.markdown(
        f"""
        <div class="stMetric">
            <div class="kpi-title">Sentimento Negativo</div>
            <div class="kpi-value">{negativas_pct:.1f}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with kpi_col4:
    st.markdown(
        f"""
        <div class="stMetric">
            <div class="kpi-title">Ações Preventivas</div>
            <div class="kpi-value">{casos_resolvidos}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")

# 2. Seção de Gráficos e Analytics
graf_col1, graf_col2 = st.columns(2)

with graf_col1:
    st.markdown("#### Distribuição de Risco Jurídico por Categoria")
    if not df_atual.empty:
        # Gráfico Plotly com cores IDP
        fig_cat = px.box(
            df_atual,
            x="categoria",
            y="risco_juridico",
            points="all",
            color_discrete_sequence=[COR_NAVY],
            labels={"categoria": "Categoria", "risco_juridico": "Risco Jurídico (%)"},
        )
        fig_cat.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_cat, use_container_width=True)

with graf_col2:
    st.markdown("#### Análise de Sentimento (Previsão NLP)")
    if not df_atual.empty:
        sent_counts = df_atual["sentimento"].value_counts().reset_index()
        sent_counts.columns = ["sentimento", "quantidade"]
        # Mapeia cores específicas do tema
        color_map = {
            "Negativo": COR_CRIMSON,
            "Neutro": "#CCCCCC",
            "Positivo": "#2CA02C",
        }
        fig_sent = px.pie(
            sent_counts,
            names="sentimento",
            values="quantidade",
            color="sentimento",
            color_discrete_map=color_map,
            hole=0.4,
        )
        fig_sent.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_sent, use_container_width=True)

st.markdown("---")

# 3. Fluxo de Reclamações em Tempo Real e Ações
st.markdown("### 📥 Fluxo de Entrada e Tomada de Decisão")
list_col, detail_col = st.columns([5, 4])

with list_col:
    st.markdown("#### Lista de Ocorrências Recentes")
    for idx, row in df_atual.iterrows():
        is_high_risk = row["risco_juridico"] >= limiar
        status_label = row["status"]

        # Define badge
        badge_html = (
            f'<span class="badge-red">ALERTA CRÍTICO ({row["risco_juridico"]:.0f}%)</span>'
            if is_high_risk
            else f'<span class="badge-gray">Risco Comum ({row["risco_juridico"]:.0f}%)</span>'
        )
        status_badge = (
            f'<span class="badge-gray">{status_label}</span>'
            if status_label == "Pendente"
            else f'<span class="badge-red" style="background-color: #2CA02C;">{status_label}</span>'
        )

        st.markdown(
            f"""
            <div class="complaint-box" style="border-left: 5px solid {COR_CRIMSON if is_high_risk else COR_NAVY};">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                    <div>
                        <b>ID #{row["id"]}</b> | <small>{row["data_hora"]}</small> | <b>Orgão: {row["orgao"]}</b>
                    </div>
                    <div>
                        {badge_html} {status_badge}
                    </div>
                </div>
                <div style="font-size: 0.9rem; color: {COR_CHARCOAL}; line-height: 1.4;">
                    "{row["texto"]}"
                </div>
                <div style="margin-top: 0.4rem; font-size: 0.75rem; color: {COR_MUTED};">
                    <b>Palavras-chave detectadas pelo NLP:</b> {", ".join(row["palavras_chave"]) if row["palavras_chave"] else "Nenhuma"}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with detail_col:
    st.markdown("#### ⚖️ Central de Ações Preventivas")
    st.markdown(
        "<small>Selecione um caso pendente de alto risco para intervir de forma proativa e evitar a judicialização do cidadão.</small>",
        unsafe_allow_html=True,
    )

    # Filtra casos pendentes de alto risco
    casos_pendentes = df_atual[df_atual["status"] == "Pendente"]

    if not casos_pendentes.empty:
        opcoes_casos = [
            f"ID #{r['id']} - Risco {r['risco_juridico']:.0f}% ({r['orgao']})"
            for idx, r in casos_pendentes.iterrows()
        ]
        selecionado = st.selectbox("Selecione a Ocorrência para Resolução:", opcoes_casos)

        id_selecionado = int(selecionado.split(" ")[1].replace("#", ""))
        caso_selecionado = df_atual[df_atual["id"] == id_selecionado].iloc[0]

        st.markdown("---")
        st.markdown("**Reclamação do Cidadão:**")
        st.warning(f'"{caso_selecionado["texto"]}"')

        st.markdown("**Diagnóstico da IA (NLP):**")
        st.markdown(
            f"- **Probabilidade de Ação Judicial:** {caso_selecionado['risco_juridico']:.1f}%"
        )
        st.markdown(f"- **Sentimento do Texto:** {caso_selecionado['sentimento']}")

        # Botões de Ação
        st.markdown("**Selecione a Ação Preventiva:**")
        col_btn1, col_btn2, col_btn3 = st.columns(3)

        with col_btn1:
            if st.button("🪄 Gerar Minuta de Acordo (IA)"):
                st.session_state["minuta_gerada"] = gerar_minuta_acordo(caso_selecionado["texto"])
                st.session_state["id_minuta_gerada"] = id_selecionado

        with col_btn2:
            if st.button("📞 Contato Ativo (Acordo)"):
                # Atualiza status na sessão
                for item in st.session_state["processed_complaints"]:
                    if item["id"] == id_selecionado:
                        item["status"] = "Contato Ativo / Acordo Realizado"
                st.success(
                    f"Contato ativo realizado com sucesso! Ocorrência #{id_selecionado} resolvida preventivamente."
                )
                if "minuta_gerada" in st.session_state:
                    del st.session_state["minuta_gerada"]
                time.sleep(1.5)
                st.rerun()

        with col_btn3:
            if st.button("📤 Enviar p/ Jurídico"):
                for item in st.session_state["processed_complaints"]:
                    if item["id"] == id_selecionado:
                        item["status"] = "Encaminhado p/ Análise de Risco"
                st.info(
                    f"Ocorrência #{id_selecionado} enviada ao departamento jurídico para parecer preliminar."
                )
                if "minuta_gerada" in st.session_state:
                    del st.session_state["minuta_gerada"]
                time.sleep(1.5)
                st.rerun()

        # Exibe minuta gerada em uma caixa de informação se ativa para o caso selecionado
        if (
            "minuta_gerada" in st.session_state
            and st.session_state.get("id_minuta_gerada") == id_selecionado
        ):
            st.markdown("---")
            st.markdown("📝 **Minuta de Acordo Sugerida (IA):**")
            st.info(st.session_state["minuta_gerada"])
    else:
        st.success("🎉 Todas as ocorrências pendentes foram resolvidas ou não há alertas ativos!")
