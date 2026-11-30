"""EquiFit — sistema de auditoría de la brecha de datos de género.

Ejecutar:  streamlit run app.py
"""

import streamlit as st

st.set_page_config(
    page_title="EquiFit · Auditoría de sesgo antropométrico",
    page_icon="docs/logo/EquiFit_favicon_512px.png",
    layout="wide",
    initial_sidebar_state="auto",  # cerrado en celular, abierto en escritorio
)

from equifit import ui  # noqa: E402

ui.estilos()
st.logo(
    "docs/logo/EquiFit_horizontal_color.svg",
    icon_image="docs/logo/EquiFit_icono_color.svg",
    size="large",
    link="https://armando4322-2.github.io/EquiFit/",
)

proyecto = [
    st.Page("vistas/inicio.py", title="Inicio", icon=":material/home:", default=True),
    st.Page("vistas/resultados.py", title="Resultados", icon=":material/insights:"),
    st.Page("vistas/metodologia.py", title="Metodología y equipo", icon=":material/menu_book:"),
]
herramienta = [
    st.Page("vistas/auditoria.py", title="Auditoría A vs B", icon=":material/balance:"),
    st.Page("vistas/datos.py", title="Exploración de datos", icon=":material/query_stats:"),
    st.Page("vistas/simulador.py", title="Pruébalo tú", icon=":material/accessibility_new:"),
    st.Page("vistas/cargar.py", title="Cargar datos", icon=":material/upload_file:"),
]

nav = st.navigation({"Proyecto": proyecto, "Herramienta de auditoría": herramienta})
if nav.title in {p.title for p in herramienta}:
    ui.barra_lateral()
else:
    with st.sidebar:
        st.caption("EquiFit · Proyecto Integrador I · TSU en Ciencia de Datos 3°B · Universidad Politécnica de Yucatán")
        st.link_button("Ver código en GitHub", ui.REPO_URL, width="stretch")
nav.run()
