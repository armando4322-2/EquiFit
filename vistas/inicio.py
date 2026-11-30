import json
from pathlib import Path

import streamlit as st

R = json.loads((Path(__file__).resolve().parents[1] / "resultados" / "encuesta_2026.json").read_text(encoding="utf-8"))
ind = {i["clave"]: i for i in R["indicadores"]}
n = R["n"]

st.image("docs/logo/EquiFit_horizontal_color.svg", width=340)
st.markdown("#### Auditoría de la brecha de datos de género en el diseño de productos")
st.markdown(
    '<p class="ef-sub">Caso piloto: el cinturón de seguridad vehicular · Universidad Politécnica de Yucatán</p>',
    unsafe_allow_html=True,
)

st.write("")
izq, der = st.columns([1.25, 1], gap="large")
with izq:
    st.markdown(
        """
Muchos productos se diseñan con medidas del cuerpo masculino como si fueran el
estándar de todas las personas. Cuando las medidas y la comodidad de las mujeres no
están en los datos, el producto parece funcionar "para todos", pero no es así.
Y los modelos de inteligencia artificial que aprenden de esos datos heredan el mismo
punto ciego.

**EquiFit** hace dos cosas. Primero, **pregunta**: encuestamos a mujeres y hombres sobre
cómo les queda el cinturón de seguridad. Segundo, **audita**: compara un modelo entrenado
con los datos de siempre contra uno que incluye el cuerpo de las mujeres.
"""
    )
    a, b = st.columns(2)
    with a:
        st.markdown(
            '<div class="ef-modelo"><span class="ef-tag ef-tag-a">Modelo A</span>'
            "<h4>Dataset estándar</h4>Solo estatura y peso: las métricas generales "
            "con las que suele diseñarse un producto.</div>",
            unsafe_allow_html=True,
        )
    with b:
        st.markdown(
            '<div class="ef-modelo"><span class="ef-tag ef-tag-b">Modelo B</span>'
            "<h4>Dataset inclusivo</h4>Agrega dónde queda el hombro respecto al cinturón, "
            "la talla de la parte de arriba y el largo del torso.</div>",
            unsafe_allow_html=True,
        )
    st.write("")
    st.markdown(
        "El cinturón es nuestro caso de estudio, pero el método sirve para auditar cualquier "
        "producto o servicio que se ajusta al cuerpo."
    )

with der:
    pb, cu = ind["presion_busto"], ind["cuello_corta"]
    with st.container(border=True):
        st.markdown(f"**Lo que encontramos** · encuesta a {R['n_total']} personas")
        st.markdown(
            f'<div class="ef-grande" style="color:var(--rosa-fuerte)">{pb["Mujer"]} de {n["Mujer"]}</div>'
            f'<p style="margin:.4rem 0 1rem">mujeres sintieron presión del cinturón en el pecho o busto. '
            f'<b>Ningún hombre lo reportó.</b></p>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'- A **{cu["Mujer"]} de {n["Mujer"]} mujeres** la banda les cruza o molesta en el cuello '
            f'(contra {cu["Hombre"]} de {n["Hombre"]} hombres).\n'
            f'- **{R["global"]["conducta_insegura"]} de {R["n_total"]} personas** han modificado cómo usan '
            "el cinturón por incomodidad."
        )
        st.page_link("vistas/resultados.py", label="Ver todos los resultados", icon=":material/arrow_forward:")

st.write("")
st.markdown("### Explora el proyecto")
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.page_link("vistas/resultados.py", label="Resultados", icon=":material/insights:")
    st.caption("Qué encontramos en la encuesta, con sus pruebas estadísticas.")
with c2:
    st.page_link("vistas/auditoria.py", label="Auditoría A vs B", icon=":material/balance:")
    st.caption("La herramienta que compara el modelo estándar contra el inclusivo.")
with c3:
    st.page_link("vistas/simulador.py", label="Pruébalo tú", icon=":material/accessibility_new:")
    st.caption("Contesta como en la encuesta y mira qué opina cada modelo.")
with c4:
    st.page_link("vistas/metodologia.py", label="Metodología y equipo", icon=":material/menu_book:")
    st.caption("Cómo se hizo el estudio, sus límites y quiénes lo hicimos.")
