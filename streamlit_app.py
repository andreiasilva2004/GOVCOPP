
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

            ("groups", "**Grupo 4**"),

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
            1561.00,
            557.33,
            461.50,
            377.17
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
        topicos = pd.read_csv(pasta / "topicos_nmf.csv", encoding="utf-8-sig")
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
    .st-key-filtros_nmf button[aria-pressed="true"] {background:#3267D5!important;color:white!important;border-color:#3267D5!important;}
    .st-key-filtros_nmf button[aria-pressed="true"] * {color:white!important;}
    .st-key-filtros_nmf button {font-size:.78rem!important;padding:5px 9px!important;}
    .st-key-filtros_nmf label {font-size:.78rem!important;}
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
    .nmf-bar {display:flex;height:25px;overflow:hidden;background:#F0F4FA;}
    .nmf-segment {display:flex;align-items:center;justify-content:center;min-width:0;overflow:hidden;white-space:nowrap;font-size:.68rem;font-weight:700;}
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

    def resumo_modelo(fonte,k):
        nomes=["Específicos","Intermédios","Transversais"]
        icons=["especifico","intermedio","transversal"]
        if fonte != "Comparar":
            c=contagens(fonte,k)
            h=f'<div class="nmf-summary"><div class="nmf-model">{ico("modelo")}Modelo selecionado<br>{fonte} — {k} tópicos</div>'
            h+=celula("Tópicos",k,"topicos","#102448")
            h+=''.join(celula(n,int(c.get(cl,0)),ic,co) for n,cl,ic,co in zip(nomes,classes,icons,cores_classes))
        else:
            h=f'<div class="nmf-summary compare"><div class="nmf-model" style="grid-row:span 2">{ico("modelo")}Comparação:<br>Títulos vs. Resumos<br>{k} tópicos</div>'
            for f in ["Títulos","Resumos"]:
                c=contagens(f,k)
                h+=f'<div class="cell"><b>{f}</b></div>'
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
            h+=f'<b>{escape(str(r.Topico))}</b><div class="nmf-bar">'
            for g,co in zip(grupos,cores):
                v=float(r[g]); lab=f"{v:.1f}%".replace(".",",")
                fg="white" if g in ["CIS","TD"] else "#102448"
                h+=f'<div class="nmf-segment" title="{g}: {lab}" style="width:{100*v/total:.8f}%;background:{co};color:{fg}">{lab if v>=12 else ""}</div>'
            cl=str(r["Classificacao"])
            h+=f'</div><div class="nmf-pill" style="background:{fundos.get(cl,"#eee")};color:{cmap.get(cl,"#102448")}">{escape(cl)}</div>'
        h+='<span></span><div class="nmf-axis"><span>0%</span><span>25%</span><span>50%</span><span>75%</span><span>100%</span></div><span></span></div>'
        st.html(h)

    with st.container(border=True,key="filtros_nmf"):
        filtros,resumo=st.columns([1,1.55],gap="small",vertical_alignment="center")
        with filtros:
            titulo("filtro","Exploração dos modelos NMF")
            fcol,kcol=st.columns([1.2,1],gap="small")
            with fcol:
                fonte=st.segmented_control("Fonte textual",["Títulos","Resumos","Comparar"],default="Resumos",key="fonte_nmf") or "Resumos"
            with kcol:
                k=st.segmented_control("Número de tópicos",[6,8],default=8,format_func=lambda n:f"{n} tópicos",key="k_nmf") or 8
        with resumo:
            resumo_modelo(fonte,k)
    if fonte=="Comparar":
        with st.container(border=True,key="nmf_criterios"):
            criterios()
        a,b=st.columns(2,gap="small")
        with a:
            with st.container(border=True,key="nmf_tabela_a"):
                tabela_topicos("Títulos",k)
        with b:
            with st.container(border=True,key="nmf_tabela_b"):
                tabela_topicos("Resumos",k)
        with st.container(border=True,key="nmf_graficos"):
            titulo("barras","Distribuição e classificação dos tópicos pelos grupos formais")
            a,b=st.columns(2,gap="medium")
            with a: grafico_distribuicao("Títulos",k)
            with b: grafico_distribuicao("Resumos",k)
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

    st.subheader("Análise de sensibilidade")

    st.info(
        "Nesta página vamos comparar os modelos "
        "com seis e oito tópicos, os títulos e "
        "os resumos e os limiares de classificação."
    )


# ==================================================
# 11. EVOLUÇÃO TEMPORAL
# ==================================================

elif st.session_state.pagina == "Evolução temporal":

    st.subheader("Evolução temporal")

    st.info(
        "Nesta página vamos apresentar "
        "a evolução temporal dos tópicos."
    )


# ==================================================
# 12. ANÁLISES COMPLEMENTARES
# ==================================================

elif st.session_state.pagina == "Análises complementares":

    st.subheader("Análises complementares")

    st.info(
        "Nesta página vamos apresentar "
        "o lift, a similaridade temática "
        "e as publicações partilhadas."
    )




