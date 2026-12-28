
import streamlit as st
import pandas as pd
import altair as alt
import time
import base64

# ==================================================
# 1. CONFIGURAÇÃO GERAL
# ==================================================

st.set_page_config(
    page_title="GOVCOPP | Análise Temática",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. ESTILO VISUAL
# ==================================================

st.html("""
<style>

:root {
    --azul: #082653;
    --texto: #102448;
    --roxo: #7134C5;
    --borda: #D4E1F2;
}

/* Página principal */

.stApp {
    background: #F8FAFE;
    color: var(--texto);
}

.block-container {
    max-width: 1800px;
    padding: 1rem 1.5rem 0.6rem;
}

header[data-testid="stHeader"] {
    background: transparent;
    height: 2rem;
}

/* ==================================================
   BARRA LATERAL
   ================================================== */

section[data-testid="stSidebar"] {
    background: var(--azul);
    width: 255px !important;
    min-width: 255px !important;
    max-width: 255px !important;
    flex-shrink: 0 !important;
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Ocultar controlos da barra lateral */

[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"],
[data-testid="stSidebarResizeHandle"] {
    display: none !important;
}

/* Espaçamentos */

section[data-testid="stSidebar"]
[data-testid="stSidebarHeader"] {
    padding: 0 !important;
    min-height: 0 !important;
    height: 0 !important;
}

section[data-testid="stSidebar"]
[data-testid="stSidebarUserContent"] {
    padding: 0.5rem 0.8rem !important;
    margin-top: 0 !important;
}

section[data-testid="stSidebar"]
[data-testid="stVerticalBlock"] {
    gap: 0.4rem !important;
}

section[data-testid="stSidebar"] hr {
    margin: 0.8rem 0 !important;
}

/* ==================================================
   CABEÇALHO DA BARRA LATERAL
   ================================================== */

.sidebar-titulo {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 4px 8px 16px;
    margin-top: 0;
    margin-bottom: 12px;
}

.sidebar-icone {
    width: 36px;
    height: 36px;
    flex-shrink: 0;
}

.sidebar-icone img {
    width: 36px;
    height: 36px;
    object-fit: contain;
    margin: 0 !important;
}

.sidebar-nome {
    font-size: 1.6rem;
    font-weight: 750;
    color: #FFFFFF !important;
    line-height: 1.2;
}

.sidebar-subtitulo {
    font-size: 0.85rem;
    font-weight: 500;
    letter-spacing: 1.5px;
    color: #A6BFDF !important;
    margin-top: 4px;
}

/* ==================================================
   BOTÕES DE NAVEGAÇÃO
   ================================================== */

section[data-testid="stSidebar"]
div.stButton button {
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-start !important;
    align-items: center !important;
    text-align: left !important;
    width: 100% !important;
    min-height: 38px !important;
    padding: 6px 8px !important;
    gap: 8px !important;
    border-radius: 8px !important;
    border: none !important;
}

section[data-testid="stSidebar"]
div.stButton button > div {
    width: auto !important;
    flex-grow: 0 !important;
    text-align: left !important;
    justify-content: flex-start !important;
}

section[data-testid="stSidebar"]
div.stButton button p {
    text-align: left !important;
    margin: 0 !important;
    font-size: 0.82rem;
    white-space: nowrap !important;
}

/* Botões não selecionados */

section[data-testid="stSidebar"]
button[kind="secondary"] {
    background: transparent !important;
    color: white !important;
}

section[data-testid="stSidebar"]
button[kind="secondary"]:hover {
    background: #173C70 !important;
}

/* Botão selecionado */

section[data-testid="stSidebar"]
button[kind="primary"] {
    background: #57ADF5 !important;
    color: #071D3C !important;
    font-weight: 650;
}

section[data-testid="stSidebar"]
button[kind="primary"] * {
    color: #071D3C !important;
}

/* ==================================================
   INFORMAÇÕES DO GRUPO
   ================================================== */

section[data-testid="stSidebar"]
.st-key-info_grupo [data-testid="stVerticalBlock"] {
    gap: 12px !important;
}

section[data-testid="stSidebar"]
.st-key-info_grupo [data-testid="stHorizontalBlock"] {
    align-items: center !important;
    min-height: 28px;
    height: auto !important;
    margin-bottom: 10px !important;
    gap: 8px !important;
}

section[data-testid="stSidebar"]
.st-key-info_grupo p {
    font-size: 0.79rem;
    line-height: 1.5 !important;
    margin: 0 !important;
}

/* ==================================================
   CABEÇALHO PRINCIPAL
   ================================================== */

.cabecalho {
    border-left: 5px solid var(--roxo);
    padding: 3px 0 3px 16px;
    margin-bottom: 5px;
}

.cabecalho h1 {
    color: var(--texto);
    font-size: clamp(1.5rem, 2.1vw, 2rem);
    font-weight: 750;
    line-height: 1.15;
    padding: 0 !important;
    margin: 0 !important;
}

.cabecalho p {
    color: #40516D;
    font-size: 0.88rem;
    line-height: 1.4;
    margin: 7px 0 0 !important;
}

/* ==================================================
   CONTEXTUALIZAÇÃO
   ================================================== */

.contexto {
    display: flex;
    align-items: center;
    gap: 14px;
    background: #F0EDFC;
    border: 1px solid #DCD5F6;
    border-radius: 11px;
    padding: 13px 17px;
    color: var(--texto);
    font-size: 0.85rem;
    line-height: 1.5;
}

.contexto-icone {
    font-size: 28px;
    color: #3267D5;
    flex-shrink: 0;
}

/* ==================================================
   INDICADORES
   ================================================== */

.indicador {
    display: flex;
    align-items: center;
    gap: 16px;
    background: #EDF5FF;
    border: 1px solid #D0E0F5;
    border-radius: 12px;
    padding: 15px 18px;
    min-height: 94px;
    box-sizing: border-box;
}

.indicador-icone {
    width: 38px;
    height: 38px;
    flex-shrink: 0;
}

.indicador-icone img {
    width: 38px;
    height: 38px;
    display: block;
    object-fit: contain;
}

.indicador-titulo {
    font-size: 0.86rem;
    font-weight: 600;
    color: #263D5F;
}

.indicador-valor {
    font-size: 1.9rem;
    font-weight: 750;
    color: var(--texto);
    line-height: 1.25;
    margin-top: 3px;
    font-variant-numeric: tabular-nums;
}

/* ==================================================
   CARTÕES DOS GRÁFICOS
   ================================================== */

.st-key-grafico_ano,
.st-key-grafico_grupo,
.st-key-grafico_partilha {
    height: 390px !important;
    min-height: 390px !important;
    box-sizing: border-box;
    background: white;
    border-radius: 12px;
}

/* Alinhamento dos três cartões */

[data-testid="stHorizontalBlock"]:has(.st-key-grafico_ano) {
    align-items: stretch !important;
}

[data-testid="stHorizontalBlock"]:has(.st-key-grafico_ano)
[data-testid="stColumn"] {
    display: flex;
    flex-direction: column;
}

/* Espaçamento interno dos cartões */

:is(.st-key-grafico_ano,
    .st-key-grafico_grupo,
    .st-key-grafico_partilha)
[data-testid="stVerticalBlock"] {
    gap: 0.65rem !important;
}

.titulo-grafico {
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--texto);
    margin-bottom: 20px;
}

.nota-grafico {
    text-align: center;
    font-size: 0.75rem;
    color: #40516D;
    line-height: 1.4;
}

/* ==================================================
   LEGENDA DOS GRUPOS
   ================================================== */

.legenda-grupos {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px 12px;
    font-size: 0.76rem;
    color: #102448;
    width: 100%;
    max-width: 290px;
    margin: 0 auto;
}

.legenda-item {
    display: flex;
    align-items: center;
    justify-content: flex-start;
    gap: 7px;
}

.legenda-cor {
    display: inline-block;
    width: 11px;
    height: 11px;
    border-radius: 3px;
    flex-shrink: 0;
}

/* ==================================================
   LEGENDA DAS PUBLICAÇÕES PARTILHADAS
   ================================================== */

.legenda-partilha {
    display: flex;
    flex-direction: column;
    gap: 10px;
    font-size: 0.76rem;
    color: #102448;
}

.partilha-linha {
    display: flex;
    align-items: center;
    gap: 7px;
}

.partilha-linha strong {
    margin-left: auto;
    white-space: nowrap;
}

/* ==================================================
   ADAPTAÇÃO A ECRÃS PEQUENOS
   ================================================== */

@media (max-width: 900px) {

    section[data-testid="stSidebar"] {
        width: 250px !important;
        min-width: 250px !important;
        max-width: 250px !important;
    }

    .block-container {
        padding: 1rem;
    }

    .indicador-valor {
        font-size: 1.4rem;
    }

    .st-key-grafico_ano,
    .st-key-grafico_grupo,
    .st-key-grafico_partilha {
        height: auto !important;
        min-height: 410px !important;
    }
}


/* Análise temática */
.st-key-filtros_nmf {background:#F0EDFC;border-radius:12px;}
.modelo-resumo {background:#EDF5FF;border:1px solid #D0E0F5;border-radius:10px;padding:12px;color:#102448;margin-bottom:4px;}
.modelo-numeros {display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;margin-top:8px;}
.modelo-numeros span {display:block;font-size:.73rem;}
.modelo-numeros strong {display:block;font-size:1.55rem;}
.tabela-nmf {width:100%;border-collapse:collapse;font-size:.78rem;color:#102448;table-layout:fixed;}
.tabela-nmf th {background:#EDF5FF;text-align:left;}
.tabela-nmf th,.tabela-nmf td {padding:9px 7px;border-bottom:1px solid #E4EAF4;vertical-align:top;overflow-wrap:anywhere;}
.tabela-nmf th:first-child {width:12%;}.tabela-nmf th:nth-child(2){width:56%;}
.criterios-nmf {display:grid;gap:8px;font-size:.78rem;color:#102448;}
.legenda-nmf {display:flex;justify-content:center;gap:12px;font-size:.75rem;color:#102448;flex-wrap:wrap;}
.legenda-nmf span {display:flex;align-items:center;gap:5px;}.legenda-nmf i {width:10px;height:10px;border-radius:2px;display:inline-block;}

</style>
""")

# ==================================================
# 3. ÍCONES
# ==================================================

icones = {

    "dashboard": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             fill="none"
             stroke="white"
             stroke-width="1.8"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M3 3v18h18"/>
            <path d="M6 15l5-5 4 3 6-8"/>

        </svg>
    """,

    "publicacoes": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             fill="none"
             stroke="#3267D5"
             stroke-width="1.7"
             stroke-linecap="round"
             stroke-linejoin="round">

            <path d="M6 2h8l5 5v15H6z"/>
            <path d="M14 2v6h5"/>
            <path d="M9 12h7M9 16h7"/>

        </svg>
    """,

    "grupos": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             fill="none"
             stroke="#3267D5"
             stroke-width="1.7"
             stroke-linecap="round"
             stroke-linejoin="round">

            <circle cx="12" cy="7" r="3"/>
            <circle cx="4" cy="9" r="2"/>
            <circle cx="20" cy="9" r="2"/>

            <path d="M7 21v-3a5 5 0 0 1 10 0v3z"/>
            <path d="M1 19v-2a3 3 0 0 1 5-2"/>
            <path d="M23 19v-2a3 3 0 0 0-5-2"/>

        </svg>
    """,

    "calendario": """
        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 24 24"
             fill="none"
             stroke="#3267D5"
             stroke-width="1.7"
             stroke-linecap="round"
             stroke-linejoin="round">

            <rect x="3" y="5" width="18" height="16" rx="2"/>
            <path d="M7 2v6M17 2v6M3 11h18"/>
            <path d="M7 15h2M12 15h2M17 15h1"/>
            <path d="M7 18h2M12 18h2"/>

        </svg>
    """
}

# Converter os ícones para Base64

icones_base64 = {
    nome: base64.b64encode(
        svg.encode("utf-8")
    ).decode("utf-8")
    for nome, svg in icones.items()
}

# ==================================================
# 4. NAVEGAÇÃO
# ==================================================

paginas = [
    ("Visão geral", ":material/home:"),
    ("Análise temática", ":material/insert_chart:"),
    ("Análise de sensibilidade", ":material/tune:"),
    ("Evolução temporal", ":material/monitoring:"),
    ("Análises complementares", ":material/account_tree:")
]

if "pagina" not in st.session_state:
    st.session_state.pagina = "Visão geral"

if "animacao_realizada" not in st.session_state:
    st.session_state.animacao_realizada = False


def mudar_pagina(nome):
    st.session_state.pagina = nome


# ==================================================
# 5. BARRA LATERAL
# ==================================================

with st.sidebar:

    # Cabeçalho Dashboard — GOVCOPP

    st.html(f"""
    <div class="sidebar-titulo">

        <div class="sidebar-icone">

            <img
                src="data:image/svg+xml;base64,{icones_base64['dashboard']}"
                alt=""
            >

        </div>

        <div>

            <div class="sidebar-nome">
                Dashboard
            </div>

            <div class="sidebar-subtitulo">
                GOVCOPP
            </div>

        </div>

    </div>
    """)

    # Navegação

    for nome, icone in paginas:

        selecionada = st.session_state.pagina == nome

        st.button(
            nome,
            icon=icone,
            use_container_width=True,
            type="primary" if selecionada else "secondary",
            key=f"nav_{nome}",
            on_click=mudar_pagina,
            args=(nome,)
        )

    st.divider()

    # Informações do grupo

    with st.container(key="info_grupo"):

        informacoes = [

            ("groups", "**Grupo 3**"),

            (
                "person",
                "Andreia Silva (134896)  \n"
                "Lesiley Lima (130478)"
            ),

            (
                "menu_book",
                "Introdução à Ciência de Dados"
            ),

            (
                "account_balance",
                "Universidade de Aveiro"
            )

        ]

        for icone, texto in informacoes:

            col_icon, col_text = st.columns(
                [1, 10],
                gap="small",
                vertical_alignment="center"
            )

            with col_icon:
                st.markdown(f":material/{icone}:")

            with col_text:
                st.markdown(texto)


# ==================================================
# 6. CABEÇALHO PRINCIPAL
# ==================================================

titulos_paginas = {
    "Visão geral": "Análise Temática das Publicações do GOVCOPP",
    "Análise temática": "Análise Temática das Publicações do GOVCOPP",
    "Análise de sensibilidade": "Análise de Sensibilidade",
    "Evolução temporal": "Evolução Temporal dos Tópicos",
    "Análises complementares": "Análises Complementares"
}

titulo_atual = titulos_paginas[st.session_state.pagina]

questao_investigacao = ""

if st.session_state.pagina == "Visão geral":

    questao_investigacao = """
    <p>
        <strong>Questão de investigação:</strong>
        Quais dos tópicos identificados através de NMF
        apresentam uma distribuição transversal aos
        diferentes grupos formais de investigação
        do GOVCOPP e quais se concentram
        predominantemente num único grupo?
    </p>
    """

st.html(f"""
<div class="cabecalho">

    <h1>{titulo_atual}</h1>

    {questao_investigacao}

</div>
""")


# ==================================================
# 7. FUNÇÃO PARA OS INDICADORES
# ==================================================

def mostrar_indicador(local, titulo, valor, icone):

    svg_base64 = icones_base64[icone]

    local.html(f"""
    <div class="indicador">

        <div class="indicador-icone">

            <img
                src="data:image/svg+xml;base64,{svg_base64}"
                width="38"
                height="38"
                alt=""
            >

        </div>

        <div>

            <div class="indicador-titulo">
                {titulo}
            </div>

            <div class="indicador-valor">
                {valor}
            </div>

        </div>

    </div>
    """)


# ==================================================
# 8. VISÃO GERAL
# ==================================================

if st.session_state.pagina == "Visão geral":

    # ----------------------------------------------
    # CONTEXTUALIZAÇÃO
    # ----------------------------------------------

    st.html("""
    <div class="contexto">

        <div class="contexto-icone">ⓘ</div>

        <div>
            <strong>O que é o GOVCOPP?</strong>
            O GOVCOPP é uma unidade de investigação da
            Universidade de Aveiro dedicada ao estudo
            da governança, competitividade e políticas
            públicas. A base de dados analisada inclui
            publicações científicas do GOVCOPP,
            obtidas na <em>Scopus</em>.
        </div>

    </div>
    """)

    # ----------------------------------------------
    # INDICADORES
    # ----------------------------------------------

    c1, c2, c3 = st.columns(3, gap="small")

    with c1:
        indicador_publicacoes = st.empty()

    with c2:
        indicador_grupos = st.empty()

    with c3:
        indicador_periodo = st.empty()

    mostrar_indicador(
        indicador_periodo,
        "Período de análise",
        "2020–2025",
        "calendario"
    )

    # Animação apenas na primeira visita

    animar = not st.session_state.animacao_realizada

    mostrar_indicador(
        indicador_publicacoes,
        "Publicações analisadas",
        "0" if animar else "2 957",
        "publicacoes"
    )

    mostrar_indicador(
        indicador_grupos,
        "Grupos de investigação",
        "0" if animar else "4",
        "grupos"
    )

    # ----------------------------------------------
    # DADOS DAS PUBLICAÇÕES POR ANO
    # ----------------------------------------------

    df_anos = pd.DataFrame({

        "Ano": [
            "2020", "2021", "2022",
            "2023", "2024", "2025"
        ],

        "Publicações": [
            403, 445, 476, 519, 526, 588
        ]

    })

    # ----------------------------------------------
    # DADOS DOS GRUPOS FORMAIS
    # ----------------------------------------------

    df_grupos = pd.DataFrame({

        "Grupo": [
            "CIS", "TD", "SAD", "PI2"
        ],

        "Publicações equivalentes": [
            1561.0,
            557.3,
            461.5,
            377.2
        ]

    })

    df_grupos["Proporção"] = (
        df_grupos["Publicações equivalentes"]
        / df_grupos["Publicações equivalentes"].sum()
    )

    df_grupos["Percentagem"] = (
        df_grupos["Proporção"] * 100
    )

    df_grupos["Etiqueta"] = df_grupos[
        "Percentagem"
    ].map(
        lambda x: f"{x:.1f}%".replace(".", ",")
    )

    df_grupos["Ordem"] = range(len(df_grupos))

    cores_grupos = [
        "#082653",
        "#3267D5",
        "#80A9EE",
        "#C4C8FA"
    ]

    # ----------------------------------------------
    # PUBLICAÇÕES PARTILHADAS
    # ----------------------------------------------

    df_partilhadas = pd.DataFrame({

        "Tipo": [
            "Partilhadas",
            "Não partilhadas"
        ],

        "Publicações": [
            241,
            2716
        ],

        "Ordem": [0, 1]

    })

    df_partilhadas["Proporção"] = (
        df_partilhadas["Publicações"]
        / df_partilhadas["Publicações"].sum()
    )

    # ----------------------------------------------
    # GRÁFICO 1 — PUBLICAÇÕES POR ANO
    # ----------------------------------------------

    base_anos = alt.Chart(df_anos).encode(

        x=alt.X(
            "Ano:N",
            title=None,
            sort=list(df_anos["Ano"]),
            axis=alt.Axis(
                labelAngle=0,
                labelColor="#102448",
                labelFontSize=11
            )
        ),

        y=alt.Y(
            "Publicações:Q",
            title="N.º de publicações",
            scale=alt.Scale(domain=[0, 680]),
            axis=alt.Axis(
                labelColor="#102448",
                titleColor="#102448",
                gridColor="#E4EAF4",
                labelFontSize=10
            )
        )

    )

    barras = base_anos.mark_bar(
        color="#7352D8",
        cornerRadiusTopLeft=5,
        cornerRadiusTopRight=5
    ).encode(

        tooltip=[
            "Ano:N",
            "Publicações:Q"
        ]

    )

    etiquetas_anos = base_anos.mark_text(
        dy=-9,
        fontSize=12,
        fontWeight="bold",
        color="#102448"
    ).encode(
        text="Publicações:Q"
    )

    grafico_anos = (
        (barras + etiquetas_anos)
        .properties(height=200)
        .configure_view(stroke=None)
        .configure(background="white")
    )

    # ----------------------------------------------
    # GRÁFICO 2 — PUBLICAÇÕES POR GRUPO
    # ----------------------------------------------

    base_grupos = alt.Chart(df_grupos).encode(

        theta=alt.Theta(
            "Publicações equivalentes:Q",
            stack=True
        ),

        order=alt.Order(
            "Ordem:Q",
            sort="ascending"
        )

    )

    anel_grupos = base_grupos.mark_arc(
        innerRadius=55,
        outerRadius=90
    ).encode(

        color=alt.Color(
            "Grupo:N",
            scale=alt.Scale(
                domain=[
                    "CIS", "TD", "SAD", "PI2"
                ],
                range=cores_grupos
            ),
            legend=None
        ),

        tooltip=[
            alt.Tooltip("Grupo:N"),

            alt.Tooltip(
                "Publicações equivalentes:Q",
                format=".2f"
            ),

            alt.Tooltip(
                "Proporção:Q",
                title="Percentagem",
                format=".1%"
            )
        ]

    )

    etiquetas_grupos = base_grupos.mark_text(
        radius=73,
        fontSize=11,
        fontWeight="bold"
    ).encode(

        text="Etiqueta:N",

        color=alt.condition(
            "datum.Grupo === 'CIS' || datum.Grupo === 'TD'",
            alt.value("white"),
            alt.value("#102448")
        )

    )

    dados_centro = pd.DataFrame({

        "Total": ["2 957"],
        "Descricao": ["Publicações"]

    })

    centro_grupos = alt.Chart(
        dados_centro
    ).mark_text(

        fontSize=23,
        fontWeight="bold",
        color="#102448",
        dy=-9

    ).encode(
        text="Total:N"
    )

    subtitulo_grupos = alt.Chart(
        dados_centro
    ).mark_text(

        fontSize=11,
        color="#40516D",
        dy=13

    ).encode(
        text="Descricao:N"
    )

    grafico_grupos = (
        (
            anel_grupos
            + etiquetas_grupos
            + centro_grupos
            + subtitulo_grupos
        )
        .properties(height=200)
        .configure_view(stroke=None)
        .configure(background="white")
    )

    # ----------------------------------------------
    # GRÁFICO 3 — PUBLICAÇÕES PARTILHADAS
    # ----------------------------------------------

    percentagem_partilhadas = (
        241 / 2957 * 100
    )

    etiqueta_partilhadas = (
        f"{percentagem_partilhadas:.1f}%"
        .replace(".", ",")
    )

    anel_partilhadas = alt.Chart(
        df_partilhadas
    ).mark_arc(

        innerRadius=64,
        outerRadius=90

    ).encode(

        theta=alt.Theta(
            "Publicações:Q",
            stack=True
        ),

        order=alt.Order(
            "Ordem:Q",
            sort="ascending"
        ),

        color=alt.Color(

            "Tipo:N",

            scale=alt.Scale(
                domain=[
                    "Partilhadas",
                    "Não partilhadas"
                ],

                range=[
                    "#3267D5",
                    "#C9DDF7"
                ]
            ),

            legend=None

        ),

        tooltip=[
            "Tipo:N",
            "Publicações:Q",

            alt.Tooltip(
                "Proporção:Q",
                title="Percentagem",
                format=".1%"
            )
        ]

    )

    dados_centro_partilha = pd.DataFrame({

        "Percentagem": [
            etiqueta_partilhadas
        ],

        "Descricao": [
            "Partilhadas"
        ]

    })

    centro_partilha = alt.Chart(
        dados_centro_partilha
    ).mark_text(

        fontSize=32,
        fontWeight="bold",
        color="#102448",
        dy=-10

    ).encode(
        text="Percentagem:N"
    )

    subtitulo_partilha = alt.Chart(
        dados_centro_partilha
    ).mark_text(

        fontSize=13,
        color="#40516D",
        dy=18

    ).encode(
        text="Descricao:N"
    )

    grafico_partilhadas = (
        (
            anel_partilhadas
            + centro_partilha
            + subtitulo_partilha
        )
        .properties(height=200)
        .configure_view(stroke=None)
        .configure(background="white")
    )

    # ----------------------------------------------
    # APRESENTAÇÃO DOS TRÊS GRÁFICOS
    # ----------------------------------------------

    g1, g2, g3 = st.columns(
        [1.15, 1.1, 0.95],
        gap="small"
    )

    # ----------------------------------------------
    # PUBLICAÇÕES POR ANO
    # ----------------------------------------------

    with g1:

        with st.container(
            border=True,
            key="grafico_ano"
        ):

            st.html("""
            <div class="titulo-grafico">
                Publicações por ano
            </div>
            """)

            st.altair_chart(
                grafico_anos,
                use_container_width=True,
                theme=None
            )

    # ----------------------------------------------
    # PUBLICAÇÕES POR GRUPO
    # ----------------------------------------------

    with g2:

        with st.container(
            border=True,
            key="grafico_grupo"
        ):

            st.html("""
            <div class="titulo-grafico">
                Publicações por grupo
            </div>
            """)

            st.altair_chart(
                grafico_grupos,
                use_container_width=True,
                theme=None
            )

            # Legenda organizada em duas colunas

            legenda = '<div class="legenda-grupos">'

            for (_, linha), cor in zip(
                df_grupos.iterrows(),
                cores_grupos
            ):

                valor = (
                    f'{linha["Publicações equivalentes"]:,.2f}'
                    .replace(",", " ")
                    .replace(".", ",")
                )

                legenda += f"""
                <div class="legenda-item">

                    <span
                        class="legenda-cor"
                        style="background:{cor};">
                    </span>

                    {linha["Grupo"]} ({valor})

                </div>
                """

            legenda += "</div>"

            st.html(legenda)

            st.html("""
            <div class="nota-grafico">
                Contagem fracionada das publicações.
            </div>
            """)

    # ----------------------------------------------
    # PUBLICAÇÕES PARTILHADAS
    # ----------------------------------------------

    with g3:

        with st.container(
            border=True,
            key="grafico_partilha"
        ):

            st.html("""
            <div class="titulo-grafico">
                Publicações partilhadas
            </div>
            """)

            st.altair_chart(
                grafico_partilhadas,
                use_container_width=True,
                theme=None
            )

            # Legenda das publicações partilhadas

            st.html("""
            <div class="legenda-partilha">

                <div class="partilha-linha">

                    <span
                        class="legenda-cor"
                        style="background:#3267D5;">
                    </span>

                    <span>Partilhadas</span>

                    <strong>241 (8,2%)</strong>

                </div>

                <div class="partilha-linha">

                    <span
                        class="legenda-cor"
                        style="background:#C9DDF7;">
                    </span>

                    <span>Não partilhadas</span>

                    <strong>2 716 (91,8%)</strong>

                </div>

            </div>
            """)

    # ----------------------------------------------
    # ANIMAÇÃO DOS INDICADORES
    # ----------------------------------------------

    if animar:

        duracao = 1.8
        inicio = time.monotonic()

        while True:

            progresso = min(
                (time.monotonic() - inicio) / duracao,
                1.0
            )

            # Desaceleração suave no final

            fator = 1 - (1 - progresso) ** 3

            n_publicacoes = round(2957 * fator)
            n_grupos = round(4 * fator)

            mostrar_indicador(
                indicador_publicacoes,
                "Publicações analisadas",
                f"{n_publicacoes:,}".replace(",", " "),
                "publicacoes"
            )

            mostrar_indicador(
                indicador_grupos,
                "Grupos de investigação",
                str(n_grupos),
                "grupos"
            )

            if progresso >= 1:
                break

            time.sleep(0.05)

        st.session_state.animacao_realizada = True


# ==================================================
# 9. ANÁLISE TEMÁTICA
# ==================================================

elif st.session_state.pagina == "Análise temática":

    from pathlib import Path
    from html import escape

    pasta = Path(__file__).resolve().parent / "dados"
    try:
        topicos = pd.read_csv(pasta / "topicos_nmf_atualizado.csv", encoding="utf-8-sig")
        distribuicao = pd.read_csv(pasta / "distribuicao_topicos.csv", encoding="utf-8-sig")
    except (OSError, ValueError) as erro:
        st.error(f"Não foi possível carregar os ficheiros da pasta dados: {erro}")
        st.stop()

    grupos = ["CIS", "TD", "SAD", "PI2"]
    cores = ["#082653", "#3267D5", "#80A9EE", "#C4C8FA"]
    classes = ["Específico", "Intermédio", "Transversal"]
    cores_classes = ["#3267D5", "#A66B13", "#16856B"]
    topicos["Interpretacao_tematica"] = topicos["Interpretacao_tematica"].fillna("...").replace(r"^\s*$", "...", regex=True)

    def selecionar(dados, fonte, k):
        return dados.loc[(dados["Fonte"] == fonte) & (dados["N_topicos"] == k)].copy()

    st.html("""<style>
    .st-key-filtros_nmf {background:#F0EDFC;border-radius:12px;}
    .st-key-filtros_nmf [data-testid="stVerticalBlock"] {gap:8px;}
    .st-key-filtros_nmf label, .st-key-filtros_nmf label * {color:#102448!important;font-size:.78rem!important;}
    .st-key-filtros_nmf button {background:#FFFFFF!important;color:#102448!important;border-color:#C5D3EC!important;font-size:.85rem!important;padding:6px 9px!important;min-width:0!important;}
    .st-key-filtros_nmf button * {color:inherit!important;}
    .st-key-filtros_nmf button:is([aria-pressed="true"],[aria-checked="true"],[data-testid*="segmented_controlActive"],[kind*="Active"]) {background:#3267D5!important;color:white!important;border-color:#3267D5!important;}
    .st-key-filtros_nmf [data-testid="stButtonGroup"] > div {flex-wrap:wrap!important;}
    .st-key-filtros_nmf button:hover {border-color:#3267D5!important;}
    .st-key-filtros_nmf,.st-key-nmf_tabela_a,.st-key-nmf_tabela_b,.st-key-nmf_criterios,.st-key-nmf_graficos {border-color:#D4E1F2!important;color:#102448!important;}
    .st-key-nmf_tabela_a,.st-key-nmf_tabela_b,.st-key-nmf_criterios,.st-key-nmf_graficos {background:white!important;border-radius:12px;}
    .nmf-head {display:flex;align-items:center;gap:9px;font-size:1rem;font-weight:750;color:#102448;margin-bottom:8px;line-height:1.25;}
    .nmf-head img {width:26px;height:26px;flex-shrink:0;}
    .nmf-sub {font-size:.78rem;font-weight:500;margin-top:3px;}
    .nmf-table {width:100%;border-collapse:collapse;table-layout:fixed;font-size:.73rem;line-height:1.35;color:#102448;}
    .nmf-table th,.nmf-table td {border:1px solid #D4E1F2;padding:6px 7px;text-align:left;overflow-wrap:anywhere;vertical-align:middle;}
    .nmf-table th {background:#DCE8FA;font-weight:700;}
    .nmf-table td:first-child {text-align:center;font-weight:750;}
    .nmf-table td:nth-child(2) {font-style:italic;}
    .nmf-table tr:nth-child(even) {background:#F8FAFE;}
    .nmf-criteria {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;font-size:.73rem;line-height:1.35;}
    .nmf-criteria > div+div {border-left:1px solid #D4E1F2;padding-left:10px;}
    .nmf-dot {display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:5px;vertical-align:middle;}
    .nmf-summary {display:grid;grid-template-columns:1.25fr repeat(4,minmax(0,1fr));align-items:center;gap:4px;color:#102448;min-height:75px;}
    .nmf-summary.compare {grid-template-columns:1.35fr 1fr repeat(3,minmax(0,1fr));}
    .nmf-summary .cell {border-left:1px solid #C5D3EC;padding:4px 7px;font-size:.7rem;line-height:1.25;}
    .nmf-summary .cell strong {display:block;font-size:1.45rem;margin-top:4px;}
    .nmf-summary img {width:21px;height:21px;vertical-align:middle;margin-right:3px;}
    .nmf-model {font-size:.82rem;font-weight:750;line-height:1.4;}
    .nmf-model img {width:30px;height:30px;display:block;margin-bottom:4px;}
    .nmf-chart-title {background:#E9E8FA;border-radius:7px;text-align:center;padding:5px;font-weight:700;font-size:.8rem;margin-bottom:8px;}
    .nmf-legend {display:flex;justify-content:center;gap:12px;font-size:.72rem;margin:5px 0 10px;}
    .nmf-chart {display:grid;grid-template-columns:24px minmax(0,1fr) 85px;gap:5px 7px;align-items:center;font-size:.72rem;color:#102448;}
    .nmf-bar {display:flex;height:19px;overflow:hidden;background:#F0F4FA;}
    .nmf-bar-wrap {min-width:0;}
    .nmf-segment {min-width:0;flex-shrink:0;}
    .nmf-small-values {display:flex;flex-wrap:wrap;justify-content:flex-start;gap:3px 12px;font-size:.75rem;line-height:1.35;margin-top:4px;}
    .nmf-small-values span {white-space:nowrap;}
    .nmf-small-values i {display:inline-block;width:7px;height:7px;border-radius:2px;margin-right:3px;}
    .nmf-chart > b,.nmf-chart > .nmf-pill {align-self:start;margin-top:2px;}
    .st-key-filtros_nmf [data-testid="stSegmentedControl"] {min-width:0;}
    .st-key-filtros_nmf [data-testid="stHorizontalBlock"]:has(.st-key-fonte_nmf):has(.st-key-k_nmf_individual),
    .st-key-filtros_nmf [data-testid="stHorizontalBlock"]:has(.st-key-fonte_nmf):has(.st-key-k_nmf_fonte_comparar) {gap:12px!important;}
    .st-key-filtros_nmf [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-fonte_nmf):has(> [data-testid="stColumn"] .st-key-k_nmf_individual) > [data-testid="stColumn"]:has(.st-key-fonte_nmf),
    .st-key-filtros_nmf [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-fonte_nmf):has(> [data-testid="stColumn"] .st-key-k_nmf_fonte_comparar) > [data-testid="stColumn"]:has(.st-key-fonte_nmf) {flex:0 0 auto!important;width:max-content!important;max-width:100%;}
    .st-key-filtros_nmf [data-testid="stButtonGroup"] {overflow:visible!important;}
    .st-key-filtros_nmf button p {font-size:.85rem!important;white-space:nowrap;}

    .nmf-pill {border-radius:20px;text-align:center;font-size:.69rem;font-weight:700;padding:4px 2px;white-space:nowrap;}
    .nmf-axis {display:flex;justify-content:space-between;font-size:.65rem;border-top:1px solid #A7B5C8;padding-top:4px;}
    </style>""")

    desenhos = {
        "filtro": '<path d="M3 4h18l-7 8v7l-4 2v-9z"/>',
        "tabela": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h8"/>',
        "balanca": '<path d="M12 3v18M5 21h14M3 7h18M6 7l-4 8h8zM18 7l-4 8h8z"/>',
        "barras": '<path d="M3 3v18h18"/><rect x="6" y="12" width="3" height="6"/><rect x="11" y="8" width="3" height="10"/><rect x="16" y="4" width="3" height="14"/>',
        "modelo": '<path d="M12 2l10 6-10 6L2 8zM2 12l10 6 10-6M2 16l10 6 10-6"/>',
        "topicos": '<path d="M3 3h10l8 8-10 10-8-8z"/><circle cx="8" cy="8" r="1.5"/>',
        "especifico": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
        "intermedio": '<path d="M3 12a9 9 0 0 1 16-6l2 3M21 3v6h-6M21 12a9 9 0 0 1-16 6l-2-3M3 21v-6h6"/>',
        "transversal": '<circle cx="5" cy="12" r="3"/><circle cx="19" cy="5" r="3"/><circle cx="19" cy="19" r="3"/><path d="M8 11l8-5M8 13l8 5"/>'
    }
    def ico(nome, cor="#3267D5"):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{desenhos[nome]}</svg>'
        return '<img alt="" src="data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'">'

    def titulo(nome, texto, sub=""):
        st.html(f'<div class="nmf-head">{ico(nome)}<div>{texto}'+(f'<div class="nmf-sub">{sub}</div>' if sub else '')+'</div></div>')

    def contagens(fonte,k):
        return selecionar(distribuicao,fonte,k)["Classificacao"].value_counts()

    def celula(nome,valor,icone,cor):
        return f'<div class="cell">{ico(icone,cor)}{nome}<strong style="color:{cor}">{valor}</strong></div>'

    def resumo_modelo(modelos):
        nomes=["Específicos","Intermédios","Transversais"]
        icons=["especifico","intermedio","transversal"]
        if len(modelos)==1:
            fonte,k=modelos[0]
            c=contagens(fonte,k)
            h=f'<div class="nmf-summary"><div class="nmf-model">{ico("modelo")}Modelo selecionado<br>{fonte} — {k} tópicos</div>'
            h+=celula("Tópicos",k,"topicos","#102448")
            h+=''.join(celula(n,int(c.get(cl,0)),ic,co) for n,cl,ic,co in zip(nomes,classes,icons,cores_classes))
        else:
            f1,k1=modelos[0]; f2,k2=modelos[1]
            desc=f"Títulos vs. Resumos<br>{k1} tópicos" if f1!=f2 else f"{f1}<br>6 vs. 8 tópicos"
            h=f'<div class="nmf-summary compare"><div class="nmf-model" style="grid-row:span 2">{ico("modelo")}Comparação:<br>{desc}</div>'
            for f,k in modelos:
                c=contagens(f,k)
                rotulo=f if f1!=f2 else f"{k} tópicos"
                h+=f'<div class="cell"><b>{rotulo}</b></div>'
                h+=''.join(celula(n,int(c.get(cl,0)),ic,co) for n,cl,ic,co in zip(nomes,classes,icons,cores_classes))
        st.html(h+'</div>')

    def tabela_topicos(fonte,k):
        d=selecionar(topicos,fonte,k)
        titulo("tabela","Tópicos identificados através do NMF",f"{fonte}, {k} tópicos")
        linhas=''.join(f'<tr><td>{escape(str(r.Topico))}</td><td>{escape(str(r.Termos_principais))}</td><td>{escape(str(r.Interpretacao_tematica))}</td></tr>' for r in d.itertuples(index=False))
        st.html('<table class="nmf-table"><colgroup><col style="width:12%"><col style="width:56%"><col style="width:32%"></colgroup><thead><tr><th>Tópico</th><th>Termos principais (10 termos)</th><th>Interpretação temática</th></tr></thead><tbody>'+linhas+'</tbody></table>')

    def criterios():
        titulo("balanca","Como são classificados os tópicos?")
        textos=["Pelo menos um grupo apresenta um peso igual ou superior a 60%.","Não satisfaz nenhum dos outros critérios.","Não é específico e pelo menos três grupos apresentam um peso superior a 15%."]
        st.html('<div class="nmf-criteria">'+''.join(f'<div><b><span class="nmf-dot" style="background:{cor}"></span>{cl}</b><div style="margin-top:5px">{txt}</div></div>' for cl,cor,txt in zip(classes,cores_classes,textos))+'</div>')

    def grafico_distribuicao(fonte,k):
        d=selecionar(distribuicao,fonte,k)
        fundos=dict(zip(classes,["#DCE8FF","#FFF0D6","#D9F3E9"]))
        cmap=dict(zip(classes,cores_classes))
        h=f'<div class="nmf-chart-title">{fonte} — {k} tópicos</div><div class="nmf-legend">'+''.join(f'<span><i class="legenda-cor" style="background:{co}"></i> {g}</span>' for g,co in zip(grupos,cores))+'</div><div class="nmf-chart"><span></span><span></span><b style="text-align:center">Classificação</b>'
        for _,r in d.iterrows():
            total=sum(float(r[g]) for g in grupos)
            h+=f'<b>{escape(str(r.Topico))}</b><div class="nmf-bar-wrap"><div class="nmf-bar">'
            valores=[]
            for g,co in zip(grupos,cores):
                v=float(r[g]); lab=f"{v:.1f}%".replace(".", ",")
                largura=100*v/total
                valores.append(f'<span><i style="background:{co}"></i>{g}: {lab}</span>')
                h+=f'<div class="nmf-segment" title="{g}: {lab}" style="width:{largura:.8f}%;background:{co}"></div>'
            h+='</div><div class="nmf-small-values">'+''.join(valores)+'</div>'
            cl=str(r["Classificacao"])
            h+=f'</div><div class="nmf-pill" style="background:{fundos.get(cl,"#eee")};color:{cmap.get(cl,"#102448")}">{escape(cl)}</div>'
        h+='<span></span><div class="nmf-axis"><span>0%</span><span>25%</span><span>50%</span><span>75%</span><span>100%</span></div><span></span></div>'
        st.html(h)

    with st.container(border=True,key="filtros_nmf"):
        filtros,resumo=st.columns([1.45,1.35],gap="small",vertical_alignment="center")
        with filtros:
            titulo("filtro","Exploração dos modelos NMF")
            fcol,kcol=st.columns([1,1.15],gap="small")
            with fcol:
                fonte=st.segmented_control("Fonte textual",["Títulos","Resumos","Comparar"],default="Resumos",key="fonte_nmf") or "Resumos"
            with kcol:
                opcoes=[6,8] if fonte=="Comparar" else [6,8,"6 vs. 8"]
                k=st.segmented_control("Número de tópicos",opcoes,default=8,format_func=lambda n:f"{n} tópicos" if isinstance(n,int) else n,key="k_nmf_fonte_comparar" if fonte=="Comparar" else "k_nmf_individual") or 8
        if fonte=="Comparar":
            modelos=[("Títulos",k),("Resumos",k)]
        elif k=="6 vs. 8":
            modelos=[(fonte,6),(fonte,8)]
        else:
            modelos=[(fonte,k)]
        with resumo:
            resumo_modelo(modelos)
    if len(modelos)==2:
        with st.container(border=True,key="nmf_criterios"):
            criterios()
        a,b=st.columns(2,gap="small")
        with a:
            with st.container(border=True,key="nmf_tabela_a"):
                tabela_topicos(*modelos[0])
        with b:
            with st.container(border=True,key="nmf_tabela_b"):
                tabela_topicos(*modelos[1])
        with st.container(border=True,key="nmf_graficos"):
            titulo("barras","Distribuição e classificação dos tópicos pelos grupos formais")
            a,b=st.columns(2,gap="medium")
            with a: grafico_distribuicao(*modelos[0])
            with b: grafico_distribuicao(*modelos[1])
        st.caption("Os tópicos dos dois modelos foram identificados independentemente; a mesma numeração não implica correspondência temática.")
    else:
        a,b=st.columns([1,1.12],gap="small")
        with a:
            with st.container(border=True,key="nmf_tabela_a"):
                tabela_topicos(fonte,k)
        with b:
            with st.container(border=True,key="nmf_criterios"):
                criterios()
            with st.container(border=True,key="nmf_graficos"):
                titulo("barras","Distribuição e classificação dos tópicos")
                grafico_distribuicao(fonte,k)


# ==================================================
# 10. ANÁLISE DE SENSIBILIDADE
# ==================================================

elif st.session_state.pagina == "Análise de sensibilidade":
    from pathlib import Path
    from html import escape
    pasta = Path(__file__).resolve().parent / "dados"
    st.html('''<style>
    .st-key-sens_filtros {background:#F0EDFC;border-radius:12px;}
    .st-key-sens_filtros label, .st-key-sens_filtros label * {color:#102448!important;}
    .st-key-sens_filtros button {background:#FFFFFF!important;color:#102448!important;border-color:#C5D3EC!important;}
    .st-key-sens_filtros button * {color:inherit!important;}
    .st-key-sens_filtros button:is([aria-pressed="true"],[aria-checked="true"],[data-testid*="segmented_controlActive"],[kind*="Active"]) {background:#3267D5!important;color:white!important;border-color:#3267D5!important;}
    .st-key-sens_filtros button:hover {border-color:#3267D5!important;}
    .st-key-sens_filtros [data-baseweb="select"] > div {background:white!important;color:#102448!important;}
    .st-key-sens_filtros [data-baseweb="select"] * {color:#102448!important;}
    .st-key-sens_tabela,.st-key-sens_grafico,.st-key-sens_explicacao {background:white!important;border-radius:12px;color:#102448!important;}
    .sens-table {width:100%;border-collapse:collapse;font-size:.78rem;color:#102448;}
    .sens-table th,.sens-table td {border:1px solid #D4E1F2;padding:8px;vertical-align:middle;}
    .sens-table th {background:#DCE8FA;text-align:left;}
    .sens-table tr:nth-child(even) {background:#F8FAFE;}
    .sens-title {font-size:1.05rem;font-weight:750;color:#102448;margin-bottom:8px;}
    </style>''')
    def sens_titulo(texto):
        st.html(f'<div class="sens-title">{escape(texto)}</div>')
    def sens_tabela(df):
        st.html(df.to_html(index=False,escape=True,classes="sens-table",border=0))
    def fmt(v,n=3):
        return f"{v:.{n}f}".replace(".",",")
    def indicador_sens(col,t,v,ico="grupos"):
        mostrar_indicador(col,t,v,ico)
    with st.container(border=True,key="sens_filtros"):
        separador=st.segmented_control("Tipo de análise",["Robustez dos modelos NMF","Sensibilidade aos limiares"],default="Robustez dos modelos NMF",key="sens_tab") or "Robustez dos modelos NMF"
        if separador=="Robustez dos modelos NMF":
            opcoes=["Títulos — 6 vs. 8 tópicos","Resumos — 6 vs. 8 tópicos","Títulos vs. Resumos — 6 tópicos","Títulos vs. Resumos — 8 tópicos"]
            comp=st.selectbox("Selecionar comparação",opcoes,key="sens_comp")
    if separador=="Sensibilidade aos limiares":
        try:
            lim_dados = pd.read_csv(pasta/"sensibilidade_limiares.csv", encoding="utf-8-sig")
            lim_est = pd.read_csv(pasta/"estabilidade_limiares.csv", encoding="utf-8-sig")
            lim_inf = pd.read_csv(pasta/"influencia_individual.csv", encoding="utf-8-sig")
            lim_sint = pd.read_csv(pasta/"sintese_influencia.csv", encoding="utf-8-sig")
        except (OSError, ValueError) as erro:
            st.error(f"Não foi possível carregar os resultados dos limiares: {erro}")
            st.info("Confirma que os quatro ficheiros CSV estão na pasta dados.")
            st.stop()

        st.html("""
        <style>
        .st-key-lim_filtros {background:#F0EDFC!important;border-radius:12px;}
        .st-key-lim_filtros label,.st-key-lim_filtros label * {color:#102448!important;}
        .st-key-lim_filtros button {background:white!important;color:#102448!important;border-color:#C5D3EC!important;}
        .st-key-lim_filtros button * {color:inherit!important;}
        .st-key-lim_filtros button:is([aria-pressed="true"],[aria-checked="true"],[data-testid*="segmented_controlActive"],[kind*="Active"]) {background:#3267D5!important;color:white!important;border-color:#3267D5!important;}
        .st-key-lim_filtros button:hover {border-color:#3267D5!important;}
        .st-key-lim_filtros [data-baseweb="select"] > div {background:white!important;color:#102448!important;}
        .st-key-lim_filtros [data-baseweb="select"] * {color:#102448!important;}
        .st-key-lim_tabela,.st-key-lim_heatmap,.st-key-lim_influencia {background:white!important;border-radius:12px;color:#102448!important;}
        .lim-note {font-size:.79rem;line-height:1.45;color:#40516D;margin:8px 0 0;}
        .lim-scroll {overflow-x:auto;}
        .lim-table {width:100%;border-collapse:collapse;font-size:.81rem;color:#102448;}
        .lim-table th,.lim-table td {border:1px solid #D4E1F2;padding:7px 8px;text-align:center;white-space:nowrap;}
        .lim-table th {background:#DCE8FA;font-weight:700;}
        .lim-table tr:nth-child(even) {background:#F8FAFE;}
        .lim-pill {display:inline-block;border-radius:5px;padding:3px 8px;font-size:.76rem;font-weight:650;}
        .lim-heat {width:100%;min-width:450px;border-collapse:separate;border-spacing:3px;color:#102448;font-size:.78rem;}
        .lim-heat th {text-align:center;font-weight:650;padding:4px;}
        .lim-heat th:first-child {text-align:left;white-space:nowrap;}
        .lim-heat td {text-align:center;border-radius:3px;padding:9px 3px;font-weight:650;font-variant-numeric:tabular-nums;}
        .lim-scale {max-width:235px;margin:12px 0 0;}
        .lim-gradient {height:10px;border-radius:3px;background:linear-gradient(90deg,#EFF5FF,#194B9C);}
        .lim-ticks {display:flex;justify-content:space-between;font-size:.72rem;color:#40516D;margin-top:3px;}
        .lim-impact {display:grid;grid-template-columns: minmax(0,1fr) auto;gap:4px 8px;align-items:center;margin-top:11px;}
        .lim-impact-label {font-size:.81rem;font-weight:700;color:#102448;grid-column:1/-1;}
        .lim-barrow {display:flex;gap:8px;align-items:center;min-width:0;}
        .lim-barlabel {flex:0 0 35px;font-size:.76rem;color:#40516D;text-align:right;}
        .lim-track {flex:1;background:#EDF2FA;height:17px;border-radius:3px;overflow:hidden;}
        .lim-fill {height:100%;border-radius:3px;}
        .lim-barval {font-size:.76rem;color:#102448;font-weight:650;text-align:right;white-space:nowrap;}
        .lim-avg {font-size:.76rem;color:#40516D;grid-column:1/-1;margin-bottom:4px;}
        .lim-global {display:flex;flex-wrap:wrap;gap:8px 16px;margin:0 0 8px;color:#102448;font-size:.8rem;}
        </style>
        """)

        lim_modelos = {
            "Resumos — 6 tópicos": ("resumo", 6),
            "Resumos — 8 tópicos": ("resumo", 8),
            "Títulos — 6 tópicos": ("titulo", 6),
            "Títulos — 8 tópicos": ("titulo", 8)
        }

        def repor_limiares():
            st.session_state.lim_part = 15
            st.session_state.lim_esp = 60
            st.session_state.lim_grupos = 3

        for chave, valor in [("lim_part", 15), ("lim_esp", 60), ("lim_grupos", 3)]:
            if chave not in st.session_state:
                st.session_state[chave] = valor

        with st.container(border=True, key="lim_filtros"):
            sens_titulo("Simulador dos critérios de classificação")
            mcol, pcol, ecol, gcol = st.columns([1.30, 1, 1, .9], gap="small")
            with mcol:
                lim_modelo = st.selectbox("Modelo NMF", list(lim_modelos), index=1, key="lim_modelo")
            with pcol:
                lim_part = st.segmented_control("Limiar de participação", [10, 15, 20], format_func=lambda v: f"{v}%", key="lim_part") or 15
            with ecol:
                lim_esp = st.segmented_control("Limiar de especificidade", [55, 60, 65], format_func=lambda v: f"{v}%", key="lim_esp") or 60
            with gcol:
                lim_min = st.segmented_control("N.º mínimo de grupos", [2, 3, 4], key="lim_grupos") or 3
            st.button("Repor critérios de referência", icon=":material/restart_alt:", key="lim_repor", on_click=repor_limiares)
            st.html('<p class="lim-note"><b>Critérios de referência:</b> participação superior a 15%, especificidade de pelo menos 60% e um mínimo de 3 grupos. A especificidade tem prioridade sobre a transversalidade; os restantes tópicos são intermédios.</p>')

        fonte_lim, k_lim = lim_modelos[lim_modelo]
        dlim = lim_dados.loc[
            (lim_dados["Campo textual"] == fonte_lim)
            & (lim_dados["N.º tópicos"] == k_lim)
            & ((lim_dados["Limiar de participação"] - lim_part/100).abs() < 1e-8)
            & ((lim_dados["Limiar de especificidade"] - lim_esp/100).abs() < 1e-8)
            & (lim_dados["N.º mínimo de grupos"] == lim_min)
        ].copy()
        if len(dlim) != k_lim:
            st.error("Não foram encontrados todos os tópicos para esta configuração.")
            st.stop()
        dlim["Alterado"] = dlim["Classificação"] != dlim["Classificação de referência"]
        est_modelo = lim_est.loc[(lim_est["Campo textual"] == fonte_lim) & (lim_est["N.º tópicos"] == k_lim)]
        dlim = dlim.merge(est_modelo[["Tópico", "Estabilidade (%)"]], on="Tópico", how="left", validate="one_to_one")
        dlim = dlim.sort_values("Tópico")

        a,b,c,d = st.columns(4, gap="small")
        for col, classe in zip([a,b,c], ["específico","intermédio","transversal"]):
            rotulos = {"específico":"Específicos","intermédio":"Intermédios","transversal":"Transversais"}
            indicador_sens(col, rotulos[classe], str(int((dlim["Classificação"] == classe).sum())))
        indicador_sens(d, "Tópicos reclassificados", f"{int(dlim['Alterado'].sum())}/{k_lim}")

        lim_cores = {"específico":("#DCE8FF","#2456AD"),"intermédio":("#FFF0D6","#936012"),"transversal":("#D9F3E9","#15745C")}
        def lim_pill(classe):
            fundo, cor = lim_cores[classe]
            return f'<span class="lim-pill" style="background:{fundo};color:{cor}">{escape(classe.capitalize())}</span>'

        with st.container(border=True, key="lim_tabela"):
            sens_titulo("Comparação das classificações dos tópicos")
            h = '<div class="lim-scroll"><table class="lim-table"><thead><tr>'
            h += ''.join(f'<th>{t}</th>' for t in ["Tópico","Classificação de referência","Classificação selecionada","Alteração","Estabilidade (27 configurações)"])
            h += '</tr></thead><tbody>'
            for _, r in dlim.iterrows():
                alteracao = '<span class="lim-pill" style="background:#FFF0D6;color:#936012">Alterada</span>' if r["Alterado"] else '<span style="color:#15745C;font-weight:650">Mantida</span>'
                h += f'<tr><td><b>{escape(r["Tópico"])}</b></td><td>{lim_pill(r["Classificação de referência"])}</td><td>{lim_pill(r["Classificação"])}</td><td>{alteracao}</td><td>{fmt(r["Estabilidade (%)"],1)}%</td></tr>'
            st.html(h+'</tbody></table></div><p class="lim-note">A classificação selecionada varia com os critérios escolhidos. A estabilidade representa a percentagem das 27 configurações em que cada tópico mantém a classificação de referência, incluindo a própria configuração de referência.</p>')

        ce, ci = st.columns([1.12, 1], gap="small")
        with ce:
            with st.container(border=True, key="lim_heatmap"):
                sens_titulo("Estabilidade das classificações por modelo")
                n_config = len(lim_dados.groupby(["Limiar de participação","Limiar de especificidade","N.º mínimo de grupos"]))
                total = len(lim_dados)
                mantidas = int((lim_dados["Classificação"] == lim_dados["Classificação de referência"]).sum())
                estaveis = int((lim_est["N.º configurações estáveis"] == n_config).sum())
                st.html(f'<div class="lim-global"><span><b>{n_config}</b> configurações</span><span><b>{fmt(100*mantidas/total,1)}%</b> de classificações mantidas</span><span><b>{estaveis}/{len(lim_est)}</b> tópicos totalmente estáveis</span></div>')
                def cor_estabilidade(v):
                    t = max(0, min(1, v/100))
                    rgb = tuple(round(x+(y-x)*t) for x,y in zip((239,245,255),(25,75,156)))
                    # Escolher a cor com melhor contraste para os números.
                    def luminancia(cores):
                        canais = [v/255 for v in cores]
                        return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),canais))
                    l = luminancia(rgb)
                    contraste_branco = 1.05/(l+.05)
                    contraste_escuro = (l+.05)/(luminancia((16,36,72))+.05)
                    return "#%02x%02x%02x" % rgb, "#FFFFFF" if contraste_branco >= contraste_escuro else "#102448"

                h = '<div class="lim-scroll"><table class="lim-heat"><thead><tr><th>Modelo</th>'
                h += ''.join(f'<th>T{t}</th>' for t in range(1,9)) + '</tr></thead><tbody>'
                for modelo, (fonte, k) in lim_modelos.items():
                    s = lim_est.loc[(lim_est["Campo textual"] == fonte) & (lim_est["N.º tópicos"] == k)].set_index("Tópico")["Estabilidade (%)"]
                    h += f'<tr><th>{escape(modelo)}</th>'
                    for t in range(1,9):
                        v = s.get(f"T{t}")
                        if pd.isna(v):
                            h += '<td style="background:#F0F2F5;color:#68768B">—</td>'
                        else:
                            fundo, cor = cor_estabilidade(v)
                            h += f'<td title="{escape(modelo)} · T{t}: {fmt(v,1)}%" style="background:{fundo};color:{cor}">{fmt(v,1)}%</td>'
                    h += '</tr>'
                h += '</tbody></table></div><div class="lim-scale"><div class="lim-gradient"></div><div class="lim-ticks"><span>0%</span><span>50%</span><span>100%</span></div></div>'
                h += '<p class="lim-note">Inclui os quatro modelos e todas as combinações; não varia com o simulador. O traço indica que o tópico não existe na solução de seis tópicos.</p>'
                st.html(h)

        with ci:
            with st.container(border=True, key="lim_influencia"):
                sens_titulo("Influência individual dos critérios")
                h = '<div class="lim-impact">'
                for _, r in lim_sint.sort_values("% tópicos alterados", ascending=False).iterrows():
                    criterio = r["Critério"]
                    h += f'<div class="lim-impact-label">{escape(criterio)}</div>'
                    valores = lim_inf.loc[lim_inf["Critério"] == criterio]
                    for i, (_, v) in enumerate(valores.iterrows()):
                        pct = float(v["% tópicos alterados"])
                        cor = "#3267D5" if i == 0 else "#88ADE9"
                        h += f'<div class="lim-barrow"><span class="lim-barlabel">{escape(str(v["Valor testado"]))}</span><div class="lim-track"><div class="lim-fill" style="width:{pct}%;background:{cor}"></div></div></div><span class="lim-barval">{fmt(pct,1)}%</span>'
                    h += f'<div class="lim-avg">Alterações no conjunto dos dois testes: <b>{fmt(r["% tópicos alterados"],1)}%</b></div>'
                h += '</div><p class="lim-note">Escala das barras: 0–100%.</p>'
                h += '<p class="lim-note">Percentagem de tópicos que mudam de classificação nos quatro modelos (28 tópicos por teste), alterando apenas um critério e mantendo os restantes nos valores de referência.</p>'
                st.html(h)
    else:
        try:
            numero=pd.read_csv(pasta/"sensibilidade_numero_topicos.csv")
            campos=pd.read_csv(pasta/"sensibilidade_fonte_textual.csv")
            metricas=pd.read_csv(pasta/"metricas_ari_nmi.csv")
            matriz=pd.read_csv(pasta/"matriz_correspondencia.csv")
        except (OSError,ValueError) as erro:
            st.error(f"Não foi possível carregar os resultados: {erro}")
            st.stop()
        if comp in opcoes[:2]:
            fonte=comp.split(" — ")[0]
            d=numero.loc[numero.Fonte==fonte].copy()
            mantidas=int(d["Mantém classificação"].sum())
            a,b=st.columns(2)
            indicador_sens(a,"Classificações mantidas",f"{mantidas}/{len(d)}")
            indicador_sens(b,"Concordância das classificações",fmt(100*mantidas/len(d),1)+"%")
            with st.container(border=True,key="sens_tabela"):
                sens_titulo("Correspondência entre os modelos de 8 e 6 tópicos")
                t=d.drop(columns="Fonte").copy()
                t["Semelhança"]=t["Semelhança"].map(lambda v:fmt(v,2))
                t["Mantém classificação"]=t["Mantém classificação"].map({True:"Sim",False:"Não"})
                sens_tabela(t)
                st.html('<p style="color:#40516D;font-size:.8rem">Cada tópico do modelo de oito tópicos é associado ao tópico mais semelhante do modelo de seis. A correspondência não é necessariamente biunívoca.</p>')
        else:
            k=6 if comp==opcoes[2] else 8
            m=metricas.loc[metricas.N_topicos==k].iloc[0]
            d=campos.loc[campos.N_topicos==k].copy()
            a,b,c,e=st.columns(4,gap="small")
            indicador_sens(a,"ARI",fmt(m.ARI))
            indicador_sens(b,"NMI",fmt(m.NMI))
            indicador_sens(c,"Publicações comparadas",f"{int(m.N_publicacoes):,}".replace(","," "),"publicacoes")
            indicador_sens(e,"Classificações mantidas",f"{int(d.Mesma_classificacao.sum())}/{len(d)}")
            with st.container(border=True,key="sens_explicacao"):
                st.html('<div style="color:#102448;font-size:.85rem"><b>ARI — Adjusted Rand Index:</b> concordância entre partições corrigida para o acaso; 1 indica concordância perfeita.<br><b>NMI — Normalized Mutual Information:</b> informação partilhada entre partições, numa escala de 0 a 1.</div>')
            with st.container(border=True,key="sens_grafico"):
                sens_titulo("Matriz de correspondência entre títulos e resumos")
                modo=st.radio("Representação",["Percentagens por linha","Frequências absolutas"],horizontal=True,key="sens_matriz_modo")
                campo="Percentagem" if modo=="Percentagens por linha" else "N_publicacoes"
                h=matriz.loc[matriz.N_topicos==k].copy()
                h["Etiqueta"]=h[campo].map(lambda v:fmt(v,1)+"%" if campo=="Percentagem" else str(int(v)))
                ordem=[f"T{i+1}" for i in range(k)]
                base=alt.Chart(h).encode(x=alt.X("Topico_resumo:N",title="Resumos",sort=ordem),y=alt.Y("Topico_titulo:N",title="Títulos",sort=ordem),tooltip=["Topico_titulo:N","Topico_resumo:N","N_publicacoes:Q",alt.Tooltip("Percentagem:Q",format=".2f")])
                limite=100 if campo=="Percentagem" else float(h[campo].max())
                chart=(base.mark_rect().encode(color=alt.Color(campo+":Q",scale=alt.Scale(domain=[0,limite],range=["#EDF5FF","#082653"])))+base.mark_text(fontSize=12).encode(text="Etiqueta:N",color=alt.condition(f"datum.{campo} > {limite*.55}",alt.value("white"),alt.value("#102448")))).properties(height=320).configure_view(stroke=None).configure_axis(labelColor="#102448",titleColor="#102448").configure_legend(labelColor="#102448",titleColor="#102448").configure(background="white")
                st.altair_chart(chart,use_container_width=True,theme=None)
                st.html('<p style="color:#40516D;font-size:.8rem">As percentagens são calculadas relativamente ao total de publicações de cada tópico dominante dos títulos (linha).</p>')
            with st.container(border=True,key="sens_tabela"):
                sens_titulo("Correspondência e concordância das classificações")
                t=d.drop(columns="N_topicos").copy()
                t["Percentagem_publicacoes"]=t["Percentagem_publicacoes"].map(lambda v:fmt(v,1)+"%")
                t["Mesma_classificacao"]=t["Mesma_classificacao"].map({True:"Sim",False:"Não"})
                t.columns=["Tópico (títulos)","Termos (títulos)","Classificação (títulos)","Tópico (resumos)","Termos (resumos)","Classificação (resumos)","Sobreposição","Mesma classificação"]
                sens_tabela(t)
                st.html('<p style="color:#40516D;font-size:.8rem">Para cada tópico dominante dos títulos, apresenta-se o tópico dos resumos com maior número de publicações em comum. A correspondência não é necessariamente biunívoca.</p>')


# ==================================================
# 11. EVOLUÇÃO TEMPORAL
# ==================================================

elif st.session_state.pagina == "Evolução temporal":
    from pathlib import Path
    from html import escape

    pasta = Path(__file__).resolve().parent / "dados"
    try:
        temporal = pd.read_csv(pasta / "evolucao_temporal.csv", encoding="utf-8-sig")
        anuais = pd.read_csv(pasta / "publicacoes_validas_ano.csv", encoding="utf-8-sig")
        nomes = pd.read_csv(pasta / "topicos_nmf_atualizado.csv", encoding="utf-8-sig")
    except (OSError, ValueError) as erro:
        st.error(f"Não foi possível carregar os dados: {erro}")
        st.stop()

    st.html('''<style>
    .st-key-temporal_filtros {background:#F0EDFC;border-radius:12px;color:#102448!important;}
    .st-key-temporal_filtros label,.st-key-temporal_filtros label * {color:#102448!important;}
    .st-key-temporal_filtros button,.st-key-temporal_linhas button {background:white!important;color:#102448!important;border-color:#C5D3EC!important;}
    .st-key-temporal_filtros button *,.st-key-temporal_linhas button * {color:inherit!important;}
    .st-key-temporal_filtros button:is([aria-pressed="true"],[aria-checked="true"],[data-testid*="segmented_controlActive"],[kind*="Active"]) {background:#3267D5!important;color:white!important;border-color:#3267D5!important;}
    .st-key-temporal_linhas,.st-key-temporal_barras {background:white!important;border-radius:12px;color:#102448!important;}
    .st-key-temporal_linhas label,.st-key-temporal_linhas label * {color:#102448!important;}
    .temporal-titulo {display:flex;align-items:center;gap:10px;font-size:1.05rem;font-weight:750;color:#102448;}
    .temporal-titulo img {width:27px;height:27px;}
    .temporal-info {border-left:1px solid #C5D3EC;padding:5px 12px;color:#102448;font-size:.8rem;}
    .temporal-info strong {display:block;font-size:1.05rem;margin-top:5px;}
    .temporal-legenda {display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.74rem;color:#102448;}
    .temporal-legenda span {display:inline-flex;align-items:center;gap:5px;}
    </style>''')

    def titulo_temporal(texto, barras=False):
        desenho = '<path d="M3 3v18h18"/><path d="M6 15l5-5 4 3 6-8"/>' if not barras else '<path d="M3 3v18h18"/><rect x="6" y="12" width="3" height="6"/><rect x="11" y="8" width="3" height="10"/><rect x="16" y="4" width="3" height="14"/>'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#3267D5" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{desenho}</svg>'
        img = base64.b64encode(svg.encode()).decode()
        st.html(f'<div class="temporal-titulo"><img alt="" src="data:image/svg+xml;base64,{img}">{escape(texto)}</div>')

    with st.container(border=True, key="temporal_filtros"):
        a,b,c,d = st.columns([1,1,1.15,1], gap="small", vertical_alignment="center")
        with a:
            fonte = st.segmented_control("Fonte textual", ["Títulos","Resumos"], default="Resumos", key="temporal_fonte") or "Resumos"
        with b:
            k = st.segmented_control("Número de tópicos", [6,8], default=8, format_func=lambda n:f"{n} tópicos", key="temporal_k") or 8
        with c:
            st.html(f'<div class="temporal-info">Modelo selecionado<strong>{fonte} — {k} tópicos</strong></div>')
        with d:
            st.html('<div class="temporal-info">Período de análise<strong>2020–2025</strong></div>')

    dados = temporal.loc[(temporal.Fonte==fonte)&(temporal.N_topicos==k)].copy()
    ordem = [f"T{i+1}" for i in range(k)]
    cores = ["#082653","#3267D5","#70A5DF","#7134C5","#16856B","#D89B32","#C35D85","#85819E"][:k]
    dados = dados.merge(nomes[["Fonte","N_topicos","Topico","Interpretacao_tematica"]], on=["Fonte","N_topicos","Topico"], how="left", validate="many_to_one")
    dados = dados.merge(anuais[["Ano",fonte]].rename(columns={fonte:"Publicacoes_validas"}), on="Ano", how="left", validate="many_to_one")
    dados["Ano"] = dados.Ano.astype(str)
    dados["Peso_formatado"] = dados.Percentagem.map(lambda v:f"{v:.1f}%".replace(".",","))
    dados["Ordem"] = dados.Topico.map({t:i for i,t in enumerate(ordem)})
    mapa_nomes = dados.drop_duplicates("Topico").set_index("Topico").Interpretacao_tematica.fillna("...").to_dict()
    escala = alt.Scale(domain=ordem, range=cores)
    tooltips = [alt.Tooltip("Ano:N",title="Ano"),alt.Tooltip("Topico:N",title="Tópico"),alt.Tooltip("Interpretacao_tematica:N",title="Interpretação temática"),alt.Tooltip("Peso_formatado:N",title="Peso médio normalizado"),alt.Tooltip("Publicacoes_validas:Q",title="Publicações válidas no ano",format="d")]
    def estilo(g):
        return g.configure_view(stroke=None).configure_axis(labelColor="#102448",titleColor="#102448",gridColor="#E4EAF4",labelFontSize=11).configure(background="white")
    def legenda():
        st.html('<div class="temporal-legenda">'+''.join(f'<span><i class="legenda-cor" style="background:{cor}"></i><b>{t}</b> — {escape(str(mapa_nomes.get(t,"...")))}</span>' for t,cor in zip(ordem,cores))+'</div>')

    with st.container(border=True,key="temporal_linhas"):
        titulo_temporal("Evolução temporal do peso dos tópicos")
        prefixo = f"temporal_{fonte}_{k}_"
        for t in ordem:
            st.session_state.setdefault(prefixo+t,True)
        def selecionar_temporal(valor):
            for t in ordem:
                st.session_state[prefixo+t] = valor
        cols = st.columns(k+4,gap="small",vertical_alignment="center")
        selecionados=[]
        for i,t in enumerate(ordem):
            with cols[i]:
                if st.checkbox(t,key=prefixo+t):
                    selecionados.append(t)
        with cols[k]:
            st.button("Todos",key="temporal_todos",on_click=selecionar_temporal,args=(True,))
        with cols[k+1]:
            st.button("Limpar",key="temporal_limpar",on_click=selecionar_temporal,args=(False,))
        if selecionados:
            linhas = alt.Chart(dados[dados.Topico.isin(selecionados)]).mark_line(point=True,strokeWidth=2.5).encode(x=alt.X("Ano:O",title="Ano de publicação",axis=alt.Axis(labelAngle=0)),y=alt.Y("Percentagem:Q",title="Peso médio normalizado (%)",scale=alt.Scale(zero=True)),color=alt.Color("Topico:N",scale=escala,legend=None),tooltip=tooltips).properties(height=260)
            st.altair_chart(estilo(linhas),use_container_width=True,theme=None)
        else:
            st.info("Seleciona pelo menos um tópico para visualizar a evolução temporal.")
        legenda()

    with st.container(border=True,key="temporal_barras"):
        titulo_temporal("Distribuição temática por ano — mapa de calor",barras=True)
        limite = max(5, 5 * __import__("math").ceil(float(temporal.Percentagem.max()) / 5))
        base = alt.Chart(dados).encode(
            x=alt.X("Ano:O", title="Ano de publicação", axis=alt.Axis(labelAngle=0, orient="top")),
            y=alt.Y("Topico:N", title=None, sort=ordem),
            tooltip=tooltips
        )
        celulas = base.mark_rect(stroke="white", strokeWidth=2, cornerRadius=3).encode(
            color=alt.Color("Percentagem:Q", title="Peso médio (%)", scale=alt.Scale(domain=[0, limite], range=["#EDF5FF", "#80A9EE", "#3267D5", "#082653"]), legend=alt.Legend(orient="bottom", direction="horizontal", gradientLength=220))
        )
        etiquetas = base.mark_text(fontSize=13, fontWeight="bold").encode(
            text="Peso_formatado:N",
            color=alt.condition(f"datum.Percentagem >= {limite * .55}", alt.value("white"), alt.value("#102448"))
        )
        mapa = (celulas + etiquetas).properties(height=34*k)
        st.altair_chart(estilo(mapa).configure_legend(labelColor="#102448",titleColor="#102448"), use_container_width=True, theme=None)
        st.html('<p style="font-size:.76rem;color:#40516D;margin:0">As células mais escuras representam pesos médios normalizados superiores. A escala de cores é comum aos quatro modelos e o mapa inclui todos os tópicos do modelo selecionado.</p>')


# ==================================================
# 12. ANÁLISES COMPLEMENTARES
# ==================================================

elif st.session_state.pagina == "Análises complementares":
    from pathlib import Path
    from html import escape
    import math

    pasta = Path(__file__).resolve().parent / "dados"
    ficheiros = [
        "lift_topicos", "similaridade_original", "similaridade_centrada",
        "comparacao_grupos", "peso_publicacoes_partilhadas",
        "comparacao_partilha", "estabilidade_classificacoes"
    ]

    try:
        comp_dados = {
            nome: pd.read_csv(pasta / f"{nome}.csv", encoding="utf-8-sig")
            for nome in ficheiros
        }
    except (OSError, ValueError) as erro:
        st.error(f"Não foi possível carregar os resultados das análises complementares: {erro}")
        st.stop()

    ordem_topicos = [f"T{i+1}" for i in range(8)]
    ordem_grupos = ["CIS", "PI2", "SAD", "TD"]

    # Nomes dos tópicos já definidos no ficheiro da análise temática.
    nomes_comp = {}
    caminho_nomes = pasta / "topicos_nmf_atualizado.csv"
    if caminho_nomes.exists():
        nomes = pd.read_csv(caminho_nomes, encoding="utf-8-sig")
        if {"Fonte", "N_topicos", "Topico", "Interpretacao_tematica"}.issubset(nomes.columns):
            nomes_comp = (nomes.loc[(nomes.Fonte == "Resumos") & (nomes.N_topicos == 8)]
                          .set_index("Topico")["Interpretacao_tematica"].fillna("...").to_dict())

    st.html("""<style>
    .st-key-comp_filtros {background:#F0EDFC!important;border-radius:12px!important;}
    .st-key-comp_filtros label,.st-key-comp_filtros label *,
    .st-key-comp_sim label,.st-key-comp_sim label * {color:#102448!important;}
    .st-key-comp_filtros button,.st-key-comp_sim button {
        background:white!important;color:#102448!important;border-color:#C5D3EC!important;
    }
    .st-key-comp_filtros button *,.st-key-comp_sim button * {color:inherit!important;}
    :is(.st-key-comp_filtros,.st-key-comp_sim) button:is([aria-pressed="true"],[aria-checked="true"],[data-testid*="segmented_controlActive"],[kind*="Active"]) {
        background:#3267D5!important;color:white!important;border-color:#3267D5!important;
    }
    :is(.st-key-comp_lift,.st-key-comp_sim,.st-key-comp_pares,.st-key-comp_peso,.st-key-comp_medias,.st-key-comp_estabilidade) {
        background:white!important;border:1px solid #D4E1F2!important;border-radius:12px!important;color:#102448!important;
    }
    .comp-head {display:flex;align-items:center;gap:9px;color:#102448;font-size:1.04rem;font-weight:750;}
    .comp-head img {width:25px;height:25px;flex-shrink:0;}
    /* Alinhamento dos cartões de publicações partilhadas */
    [data-testid="stHorizontalBlock"]:has(.st-key-comp_peso):has(.st-key-comp_medias) {
        align-items:stretch!important;
    }
    [data-testid="stHorizontalBlock"]:has(.st-key-comp_peso):has(.st-key-comp_medias) > [data-testid="stColumn"] {
        display:flex!important;flex-direction:column!important;
    }
    [data-testid="stHorizontalBlock"]:has(.st-key-comp_peso):has(.st-key-comp_medias) > [data-testid="stColumn"] > div {
        flex:1 1 auto;
    }
    :is(.st-key-comp_peso,.st-key-comp_medias) {height:100%!important;box-sizing:border-box;}
    :is(.st-key-comp_peso,.st-key-comp_medias) .comp-head {min-height:28px;}
    .comp-chart-legend {display:flex;align-items:center;gap:14px;flex-wrap:wrap;min-height:28px;color:#102448;font-size:.79rem;}
    .comp-chart-legend span {display:inline-flex;align-items:center;gap:6px;white-space:nowrap;}
    .comp-chart-legend i {display:inline-block;width:11px;height:11px;border-radius:2px;flex-shrink:0;}
    .comp-chart-legend .comp-ref {color:#925708;font-weight:700;}
    .comp-chart-legend .comp-ref i {height:0;width:18px;border-top:2px dashed #D58A25;border-radius:0;}
    @media (max-width: 760px) {
        :is(.st-key-comp_peso,.st-key-comp_medias) {height:auto!important;}
    }
    .comp-modelo {display:flex;align-items:center;gap:10px;font-size:.96rem;font-weight:700;color:#102448;}
    .comp-modelo img {width:26px;height:26px;}
    .comp-note {font-size:.77rem;line-height:1.4;color:#40516D;margin:0;}
    .comp-scroll {overflow-x:auto;}
    .comp-table {border-collapse:collapse;width:100%;font-size:.77rem;color:#102448;}
    .comp-table th,.comp-table td {border:1px solid #D4E1F2;padding:6px 8px;text-align:center;vertical-align:middle;}
    .comp-table th {background:#DCE8FA;font-weight:700;}
    .comp-table tr:nth-child(even) {background:#F1F5FC;}
    .comp-kpi {display:flex;align-items:center;gap:18px;padding:14px;background:#F0EDFC;border-radius:10px;color:#102448;}
    .comp-kpi strong {font-size:2rem;white-space:nowrap;line-height:1;}
    .comp-kpi span {font-size:.83rem;line-height:1.4;}
    .comp-classe {display:inline-block;padding:4px 10px;border-radius:6px;font-weight:700;}
    </style>""")

    desenhos_comp = {
        "modelo": '<path d="M12 2l10 6-10 6L2 8zM2 12l10 6 10-6M2 16l10 6 10-6"/>',
        "mapa": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/>',
        "rede": '<circle cx="12" cy="5" r="3"/><circle cx="5" cy="18" r="3"/><circle cx="19" cy="18" r="3"/><path d="M10 8l-4 7m8-7 4 7M8 18h8"/>',
        "barras": '<path d="M3 3v18h18"/><rect x="6" y="12" width="3" height="6"/><rect x="11" y="8" width="3" height="10"/><rect x="16" y="4" width="3" height="14"/>',
        "escudo": '<path d="M12 2l8 3v6c0 5-3 8-8 11-5-3-8-6-8-11V5zM8 12l3 3 5-6"/>',
    }

    def comp_icone(nome):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#3267D5" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{desenhos_comp[nome]}</svg>'
        return f'<img alt="" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'

    def comp_titulo(nome, texto):
        st.html(f'<div class="comp-head">{comp_icone(nome)}{escape(texto)}</div>')

    def comp_nota(texto):
        st.html(f'<p class="comp-note">{escape(texto)}</p>')

    def comp_fmt(valor, casas=2):
        return f"{valor:.{casas}f}".replace(".", ",")

    def comp_texto_branco(valor, dominio, cores):
        # Escolhe a cor do texto pelo contraste com a cor de fundo real.
        def rgb(cor):
            return tuple(int(cor[i:i+2], 16) / 255 for i in (1, 3, 5))

        def luminancia(cor):
            linear = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in cor]
            return sum(c * w for c, w in zip(linear, (.2126, .7152, .0722)))

        valor = min(max(float(valor), dominio[0]), dominio[-1])
        i = next((j for j in range(len(dominio)-1) if valor <= dominio[j+1]), len(dominio)-2)
        frac = (valor - dominio[i]) / (dominio[i+1] - dominio[i])
        fundo = tuple(a + frac * (b-a) for a, b in zip(rgb(cores[i]), rgb(cores[i+1])))
        l_fundo = luminancia(fundo)
        l_escuro = luminancia(rgb("#102448"))
        contraste_branco = 1.05 / (l_fundo + .05)
        contraste_escuro = (max(l_fundo, l_escuro) + .05) / (min(l_fundo, l_escuro) + .05)
        return contraste_branco > contraste_escuro

    def comp_tabela(df):
        st.html('<div class="comp-scroll">' +
                df.to_html(index=False, escape=True, classes="comp-table", border=0) +
                '</div>')

    def comp_estilo(grafico):
        return (grafico.configure_view(stroke=None)
                .configure_axis(labelColor="#102448", titleColor="#102448",
                                gridColor="#E4EAF4", labelFontSize=11, titleFontSize=11)
                .configure_legend(labelColor="#102448", titleColor="#102448",
                                  labelFontSize=10, titleFontSize=11)
                .configure(background="white"))

    with st.container(border=True, key="comp_filtros"):
        st.html(f'<div class="comp-modelo">{comp_icone("modelo")}Modelo analisado: Resumos — 8 tópicos</div>')
        secao_comp = st.segmented_control(
            "Tipo de análise",
            ["Perfis temáticos dos grupos", "Publicações partilhadas"],
            default="Perfis temáticos dos grupos",
            label_visibility="collapsed",
            key="comp_seccao"
        ) or "Perfis temáticos dos grupos"

    if secao_comp == "Perfis temáticos dos grupos":
        a, b = st.columns(2, gap="small")

        with a:
            with st.container(border=True, key="comp_lift"):
                comp_titulo("mapa", "Especialização temática dos grupos (Lift)")

                lift_long = comp_dados["lift_topicos"].melt(
                    id_vars="Grupo", var_name="Topico", value_name="Lift"
                )
                lift_long["Etiqueta"] = lift_long.Lift.map(comp_fmt)
                lift_long["Nome"] = lift_long.Topico.map(nomes_comp).fillna("...")
                max_lift = max(2, math.ceil(float(lift_long.Lift.max()) * 2) / 2)
                dominio_lift = [0, 1, max_lift]
                cores_lift = ["#E8AC59", "#FCFCFC", "#0849A8"]
                lift_long["Texto_branco"] = lift_long.Lift.map(
                    lambda v: comp_texto_branco(v, dominio_lift, cores_lift)
                )
                base = alt.Chart(lift_long).encode(
                    x=alt.X("Grupo:N", title=None, sort=ordem_grupos,
                            axis=alt.Axis(orient="top", labelAngle=0)),
                    y=alt.Y("Topico:N", title=None, sort=ordem_topicos),
                    tooltip=[alt.Tooltip("Grupo:N", title="Grupo"),
                             alt.Tooltip("Topico:N", title="Tópico"),
                             alt.Tooltip("Nome:N", title="Interpretação temática"),
                             alt.Tooltip("Lift:Q", format=".3f")]
                )
                ret = base.mark_rect(stroke="white", strokeWidth=2).encode(
                    color=alt.Color("Lift:Q", title="Lift",
                                    scale=alt.Scale(domain=dominio_lift, range=cores_lift,
                                                    interpolate="rgb", nice=False),
                                    legend=alt.Legend(orient="right", direction="vertical",
                                                      gradientLength=190, gradientThickness=13,
                                                      values=sorted(set([v for v in [0, 1, 2, 3] if v <= max_lift] + [max_lift]))))
                )
                txt = base.mark_text(fontSize=12, fontWeight="bold").encode(
                    text="Etiqueta:N",
                    color=alt.condition("datum.Texto_branco", alt.value("white"), alt.value("#102448"))
                )
                st.altair_chart(comp_estilo((ret + txt).properties(height=232)),
                                use_container_width=True, theme=None)
                comp_nota("Lift > 1: tópico sobrerrepresentado no grupo; lift < 1: sub-representado. A referência é a distribuição temática global.")

        with b:
            with st.container(border=True, key="comp_sim"):
                comp_titulo("rede", "Similaridade temática entre grupos (cosseno)")
                modo = st.segmented_control(
                    "Tipo de similaridade", ["Original", "Centrada"],
                    default="Original", label_visibility="collapsed", key="comp_modo_sim"
                ) or "Original"
                sim = comp_dados["similaridade_original" if modo == "Original" else "similaridade_centrada"]
                sim_long = sim.melt(id_vars="Grupo", var_name="Grupo_coluna", value_name="Similaridade")
                sim_long["Similaridade"] = sim_long.Similaridade.clip(-1, 1)
                sim_long["Etiqueta"] = sim_long.Similaridade.map(lambda v: comp_fmt(v, 3))
                if modo == "Original":
                    dominio_sim = [0, 1]
                    cores_sim = ["#EAF3FF", "#082653"]
                    marcas_sim = [0, .25, .5, .75, 1]
                else:
                    dominio_sim = [-1, 0, 1]
                    cores_sim = ["#D38A35", "#FFFFFF", "#082653"]
                    marcas_sim = [-1, -.5, 0, .5, 1]
                escala_sim = alt.Scale(domain=dominio_sim, range=cores_sim,
                                        interpolate="rgb", nice=False)
                sim_long["Texto_branco"] = sim_long.Similaridade.map(
                    lambda v: comp_texto_branco(v, dominio_sim, cores_sim)
                )
                base = alt.Chart(sim_long).encode(
                    x=alt.X("Grupo_coluna:N", title=None, sort=ordem_grupos,
                            axis=alt.Axis(orient="top", labelAngle=0)),
                    y=alt.Y("Grupo:N", title=None, sort=ordem_grupos),
                    tooltip=[alt.Tooltip("Grupo:N", title="Grupo"),
                             alt.Tooltip("Grupo_coluna:N", title="Outro grupo"),
                             alt.Tooltip("Similaridade:Q", format=".3f")]
                )
                ret = base.mark_rect(stroke="white", strokeWidth=2).encode(
                    color=alt.Color("Similaridade:Q", scale=escala_sim, title="Similaridade",
                                    legend=alt.Legend(orient="right", direction="vertical", gradientLength=145, gradientThickness=13, values=marcas_sim))
                )
                txt = base.mark_text(fontSize=12, fontWeight="bold").encode(
                    text="Etiqueta:N",
                    color=alt.condition("datum.Texto_branco", alt.value("white"), alt.value("#102448"))
                )
                st.altair_chart(comp_estilo((ret + txt).properties(height=184)),
                                use_container_width=True, theme=None)
                comp_nota("Original: compara os perfis temáticos. Centrada: compara os desvios face ao perfil global (lift − 1), permitindo valores negativos.")

        with st.container(border=True, key="comp_pares"):
            comp_titulo("mapa", "Similaridade temática e publicações partilhadas entre pares de grupos")
            pares = comp_dados["comparacao_grupos"].copy()
            for coluna in ["Similaridade temática", "Similaridade centrada"]:
                pares[coluna] = pares[coluna].map(lambda v: comp_fmt(v, 3))
            pares["% do grupo menor"] = pares["% do grupo menor"].map(lambda v: comp_fmt(v, 1) + "%")
            pares = pares.rename(columns={
                "Similaridade temática": "Similaridade original",
                "Publicações partilhadas": "N.º de publicações em comum",
                "% do grupo menor": "% das publicações do grupo menor"
            })
            comp_tabela(pares)
            comp_nota("Uma publicação associada a três grupos é contabilizada em cada um dos três pares. A proximidade temática não implica colaboração direta.")

    else:
        a, b = st.columns([1, 1.2], gap="small")
        with a:
            with st.container(border=True, key="comp_peso"):
                comp_titulo("barras", "Peso das publicações partilhadas por tópico")
                peso = comp_dados["peso_publicacoes_partilhadas"].rename(
                    columns={"Tópico": "Topico", "% peso de publicações partilhadas": "Peso",
                             "Referência global (%)": "Referencia"}
                ).copy()
                peso["Etiqueta"] = peso.Peso.map(lambda v: comp_fmt(v, 1) + "%")
                peso["Nome"] = peso.Topico.map(nomes_comp).fillna("...")
                ref = float(peso.Referencia.iloc[0])
                max_peso = max(float(peso.Peso.max()), ref)
                limite = 2 * math.ceil((max_peso + 2.5) / 2)
                base = alt.Chart(peso).encode(
                    x=alt.X("Peso:Q", title="Peso do tópico (%)", scale=alt.Scale(domain=[0, limite])),
                    y=alt.Y("Topico:N", sort=ordem_topicos, title=None),
                    tooltip=[alt.Tooltip("Topico:N", title="Tópico"),
                             alt.Tooltip("Nome:N", title="Interpretação temática"),
                             alt.Tooltip("Etiqueta:N", title="Peso de publicações partilhadas")]
                )
                barras = base.mark_bar(color="#3267D5", cornerRadiusEnd=3, size=17)
                etiquetas = base.mark_text(align="left", dx=5, fontSize=11, color="#102448").encode(text="Etiqueta:N")
                linha = alt.Chart(pd.DataFrame({"Ref": [ref]})).mark_rule(
                    color="#D58A25", strokeDash=[5, 4], strokeWidth=2
                ).encode(x="Ref:Q", tooltip=[alt.Tooltip("Ref:Q", title="Referência global (%)", format=".2f")])
                st.html(f'<div class="comp-chart-legend"><span class="comp-ref"><i></i>Referência global: {comp_fmt(ref, 1)}%</span></div>')
                st.altair_chart(comp_estilo((barras + linha + etiquetas).properties(height=242)),
                                use_container_width=True, theme=None)
                comp_nota("Percentagem do peso total de cada tópico que provém de publicações partilhadas. A linha indica a proporção global dessas publicações.")

        with b:
            with st.container(border=True, key="comp_medias"):
                comp_titulo("barras", "Comparação dos pesos médios dos tópicos")
                medias = comp_dados["comparacao_partilha"].rename(columns={"Tópico": "Topico"})
                medias = medias.melt(id_vars="Topico", value_vars=["Partilhadas", "Não partilhadas"],
                                     var_name="Tipo", value_name="Peso")
                medias["Percentagem"] = medias.Peso * 100
                medias["Etiqueta"] = medias.Percentagem.map(lambda v: comp_fmt(v, 1) + "%")
                medias["Nome"] = medias.Topico.map(nomes_comp).fillna("...")
                tipos = ["Partilhadas", "Não partilhadas"]
                teto = 5 * math.ceil((float(medias.Percentagem.max()) + 4) / 5)
                base = alt.Chart(medias).encode(
                    x=alt.X("Topico:N", title="Tópico", sort=ordem_topicos, axis=alt.Axis(labelAngle=0)),
                    xOffset=alt.XOffset("Tipo:N", sort=tipos),
                    y=alt.Y("Percentagem:Q", title="Peso médio (%)", scale=alt.Scale(domain=[0, teto])),
                    tooltip=[alt.Tooltip("Topico:N", title="Tópico"),
                             alt.Tooltip("Nome:N", title="Interpretação temática"),
                             alt.Tooltip("Tipo:N", title="Publicações"),
                             alt.Tooltip("Etiqueta:N", title="Peso médio")]
                )
                barras = base.mark_bar(cornerRadiusEnd=2).encode(
                    color=alt.Color("Tipo:N", title=None,
                                    scale=alt.Scale(domain=tipos, range=["#1044A1", "#92BDF0"]),
                                    legend=None)
                )
                etiquetas = base.mark_text(dy=-6, fontSize=10, color="#102448").encode(text="Etiqueta:N")
                st.html('<div class="comp-chart-legend"><span><i style="background:#1044A1"></i>Partilhadas</span><span><i style="background:#92BDF0"></i>Não partilhadas</span></div>')
                st.altair_chart(comp_estilo((barras + etiquetas).properties(height=242)),
                                use_container_width=True, theme=None)
                comp_nota("Compara o peso médio normalizado de cada tópico nas publicações associadas a vários grupos e nas associadas a um único grupo.")

        with st.container(border=True, key="comp_estabilidade"):
            comp_titulo("escudo", "Estabilidade das classificações")
            estabilidade = comp_dados["estabilidade_classificacoes"].copy()
            mudou = estabilidade["Classificação"].str.strip().str.lower().ne(
                estabilidade["Classificação (total)"].str.strip().str.lower()
            )
            mantidos = int((~mudou).sum())
            total = len(estabilidade)
            a, b = st.columns([1, 1.5], gap="small", vertical_alignment="center")
            with a:
                st.html(f'<div class="comp-kpi"><strong>{mantidos}/{total}</strong><span>tópicos mantêm a classificação após excluir as publicações partilhadas.</span></div>')
            with b:
                alterados = estabilidade.loc[mudou, ["Tópico", "Classificação (total)", "Classificação"]].copy()
                alterados.columns = ["Tópico", "Com todas as publicações", "Sem publicações partilhadas"]
                if alterados.empty:
                    comp_nota("Nenhum tópico mudou de classificação.")
                else:
                    for col in alterados.columns[1:]:
                        alterados[col] = alterados[col].str.capitalize()
                    comp_tabela(alterados)
            comp_nota("A distribuição por grupos é recalculada sem as publicações partilhadas, mantendo os tópicos do modelo NMF original e os mesmos critérios de classificação.")
            with st.expander("Consultar a classificação de todos os tópicos"):
                tabela = estabilidade[["Tópico", "Classificação (total)", "Classificação"]].copy()
                tabela.columns = ["Tópico", "Com todas as publicações", "Sem publicações partilhadas"]
                for col in tabela.columns[1:]:
                    tabela[col] = tabela[col].str.capitalize()
                comp_tabela(tabela)



