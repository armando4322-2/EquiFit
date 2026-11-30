import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from equifit import config as C
from equifit import ui

R = json.loads((Path(__file__).resolve().parents[1] / "resultados" / "encuesta_2026.json").read_text(encoding="utf-8"))
n = R["n"]
ind = {i["clave"]: i for i in R["indicadores"]}
NOMBRE = {"Mujer": "Mujeres", "Hombre": "Hombres"}


def p_texto(p: float) -> str:
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"


st.markdown("# Resultados")
st.markdown(
    f'<p class="ef-sub">Encuesta EquiFit 2026 · {R["n_total"]} participantes ({n["Mujer"]} mujeres y '
    f'{n["Hombre"]} hombres) · del 20 al 26 de noviembre de 2026 · Universidad Politécnica de Yucatán</p>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Hallazgo principal
# ---------------------------------------------------------------------------
pb = ind["presion_busto"]
st.write("")
with st.container(border=True):
    izq, der = st.columns([1.1, 1], gap="large")
    with izq:
        st.markdown(
            f'<div class="ef-grande" style="font-size:3.4rem;color:var(--rosa-fuerte)">{pb["Mujer"]} de {n["Mujer"]}</div>'
            f'<p style="font-size:1.15rem;margin:.6rem 0 0">mujeres sintieron presión del cinturón en el pecho o busto. '
            f'<b>Ningún hombre lo reportó</b> ({pb["Hombre"]} de {n["Hombre"]}).</p>',
            unsafe_allow_html=True,
        )
    with der:
        st.markdown(
            f"Es la única diferencia entre grupos que resulta **estadísticamente significativa** con esta muestra "
            f"(prueba exacta de Fisher, {p_texto(pb['p_fisher'])}). Muestra el punto que EquiFit quiere auditar: "
            "una molestia que aparece en un grupo y no en el otro, en una zona del cuerpo que el diseño estándar "
            "no considera."
        )

# ---------------------------------------------------------------------------
# Indicadores por grupo
# ---------------------------------------------------------------------------
st.write("")
st.markdown("### ¿Con qué frecuencia reportan molestias mujeres y hombres?")
orden = ["presion_busto", "cuello_corta", "alguna_molestia", "conducta_insegura", "ajusta"]
fig = go.Figure()
for g in C.GRUPOS:
    vals = [ind[k][g] / n[g] for k in orden]
    fig.add_bar(
        y=[ind[k]["texto"] for k in orden], x=vals, orientation="h", name=NOMBRE[g],
        marker=dict(color=C.COLOR_GRUPO[g], line=dict(width=2, color="#f6f1fb"), cornerradius=4),
        text=[f"{ind[k][g]} de {n[g]}" for k in orden], textposition="outside", cliponaxis=False,
        textfont=dict(color=ui.TINTA, size=12),
        hovertemplate="%{y}<br>" + NOMBRE[g] + ": %{text} (%{x:.0%})<extra></extra>",
    )
fig.update_yaxes(autorange="reversed", title=None)
fig.update_xaxes(tickformat=".0%", range=[0, 1.05], title="Participantes del grupo", showgrid=True,
                 gridcolor=ui.REJILLA)
fig = ui.layout(fig, None, 420, pct=False)
fig.update_layout(barmode="group", margin=dict(l=10, r=40, t=30, b=10))
st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

tabla = pd.DataFrame([{
    "Indicador": i["texto"],
    "Mujeres": f'{i["Mujer"]} de {n["Mujer"]} ({i["Mujer"] / n["Mujer"]:.0%})',
    "Hombres": f'{i["Hombre"]} de {n["Hombre"]} ({i["Hombre"] / n["Hombre"]:.0%})',
    "Prueba exacta de Fisher": p_texto(i["p_fisher"]),
    "¿Diferencia significativa? (α = 0.05)": "Sí" if i["p_fisher"] < 0.05 else "No",
} for i in R["indicadores"]])
with st.expander("Ver la tabla con todas las pruebas"):
    st.dataframe(tabla, hide_index=True, width="stretch")
st.caption(
    "Con 15 personas por grupo, solo diferencias grandes alcanzan significancia. Que una diferencia no sea "
    "significativa no demuestra que no exista: la molestia en el cuello (47 % contra 20 %) apunta en la misma "
    "dirección y necesita una muestra mayor para confirmarse."
)

# ---------------------------------------------------------------------------
# Posición de la banda
# ---------------------------------------------------------------------------
st.divider()
st.markdown("### La posición de la banda se relaciona con la comodidad")
b = R["banda"]
cortas = ["Sobre el<br>cuello", "Entre cuello<br>y hombro", "Centro del<br>hombro", "Borde del<br>hombro o brazo"]
c1, c2 = st.columns(2, gap="large")
with c1:
    fig = go.Figure()
    for g in C.GRUPOS:
        fig.add_bar(
            x=cortas, y=b["por_genero"][g], name=NOMBRE[g],
            marker=dict(color=C.COLOR_GRUPO[g], line=dict(width=2, color="#f6f1fb"), cornerradius=4),
            text=b["por_genero"][g], textposition="outside", cliponaxis=False,
            textfont=dict(color=ui.TINTA), hovertemplate="%{x}<br>" + NOMBRE[g] + ": %{y} personas<extra></extra>",
        )
    fig.update_yaxes(title="Personas", dtick=2)
    st.plotly_chart(ui.layout(fig, "Dónde pasó la banda diagonal", 340, pct=False),
                    width="stretch", config={"displayModeBar": False})
    st.caption(
        f'Las 4 personas a quienes la banda les pasa sobre el cuello son mujeres. Entre los hombres nadie lo reportó.'
    )
with c2:
    fig = go.Figure(go.Bar(
        x=cortas, y=b["comodidad_media"],
        marker=dict(color="#5b3a95", cornerradius=4),
        text=[f"{v:.1f}" for v in b["comodidad_media"]], textposition="outside", cliponaxis=False,
        textfont=dict(color=ui.TINTA),
        customdata=b["n"], hovertemplate="%{x}<br>Comodidad media: %{y:.2f}<br>%{customdata} personas<extra></extra>",
    ))
    fig.update_yaxes(title="Comodidad media (1 a 5)", range=[0, 5.4])
    st.plotly_chart(ui.layout(fig, "Comodidad según la posición de la banda", 340, pct=False),
                    width="stretch", config={"displayModeBar": False})
    st.caption(
        f"Todas las personas, sin separar por grupo. La diferencia entre posiciones es significativa "
        f"(Kruskal-Wallis, {p_texto(b['p_kruskal'])}). Cuando la banda cruza el cuello, la comodidad cae a la mitad."
    )

# ---------------------------------------------------------------------------
# Escalas de comodidad y ajuste
# ---------------------------------------------------------------------------
st.divider()
st.markdown("### Comodidad y ajuste en escala del 1 al 5")
cols = st.columns(len(R["likert"]), gap="large")
for col, lk in zip(cols, R["likert"]):
    with col:
        fig = go.Figure()
        for g in C.GRUPOS:
            fig.add_bar(
                x=[str(k) for k in range(1, 6)], y=lk["distribucion"][g], name=NOMBRE[g],
                marker=dict(color=C.COLOR_GRUPO[g], line=dict(width=2, color="#f6f1fb"), cornerradius=4),
                hovertemplate="Respuesta %{x}<br>" + NOMBRE[g] + ": %{y} personas<extra></extra>",
            )
        fig.update_xaxes(title="1 = muy mal · 5 = muy bien")
        fig.update_yaxes(title="Personas", dtick=2)
        st.plotly_chart(ui.layout(fig, lk["texto"], 300, pct=False), width="stretch",
                        config={"displayModeBar": False})
        st.caption(
            f"Media: mujeres {lk['media']['Mujer']:.2f}, hombres {lk['media']['Hombre']:.2f} "
            f"(Mann-Whitney, {p_texto(lk['p_mann_whitney'])}, sin diferencia significativa)."
        )
st.markdown(
    "La calificación general es parecida en ambos grupos. La diferencia aparece cuando se pregunta **dónde** "
    "molesta: un promedio de comodidad esconde que el problema se concentra en zonas del cuerpo distintas."
)

# ---------------------------------------------------------------------------
# Conductas y comentarios
# ---------------------------------------------------------------------------
st.divider()
st.markdown("### Lo que la gente hace cuando el cinturón le incomoda")
gl, com = R["global"], R["comentarios"]
def cifra(col, valor, texto):
    col.markdown(f'<div class="ef-grande">{valor}</div><p class="ef-sub" style="margin-top:.4rem">{texto}</p>',
                 unsafe_allow_html=True)


k1, k2, k3 = st.columns(3, gap="large")
cifra(k1, f'{gl["conducta_insegura"]} de {R["n_total"]}', "han modificado cómo usan el cinturón por incomodidad")
cifra(k2, f'{gl["bajo_brazo_o_espalda"]} de {R["n_total"]}',
      "han pasado la banda bajo el brazo o tras la espalda, posiciones que anulan buena parte de la protección")
cifra(k3, f'{gl["usa_siempre"]} de {R["n_total"]}', "usan siempre el cinturón")
st.write("")
st.markdown(
    f"De los {com['escritos']} comentarios escritos, {com['cuello']} mencionan que la banda roza el cuello o se "
    f"recorre hacia él al voltear o moverse, {com['se_sale_del_hombro']} que se sentía como si fuera a salirse del "
    f"hombro al frenar y {com['pide_ajustar_altura']} pide poder bajar su altura. {com['le_quedo_bien']} dicen que "
    "les quedó bien."
)

# ---------------------------------------------------------------------------
# Conclusiones y alcance
# ---------------------------------------------------------------------------
st.divider()
c1, c2 = st.columns(2, gap="large")
with c1:
    st.markdown("### Qué concluimos")
    st.markdown(
        """
1. **Las mujeres reportan una molestia que los hombres no tienen:** presión en el pecho o busto (40 % contra 0 %).
2. **La posición de la banda se relaciona con la comodidad:** sobre el cuello, la comodidad media es 2.0;
   sobre el centro del hombro, 4.0.
3. **La banda solo cruzó el cuello de mujeres** (4 de 15). Es coherente con nuestra hipótesis de un anclaje
   pensado para hombros más altos, que la fase 2 podrá probar con medidas del cuerpo.
4. **La incomodidad lleva a usos inseguros:** 2 de cada 3 personas han modificado cómo se ponen el cinturón.
"""
    )
with c2:
    st.markdown("### Qué falta medir")
    st.markdown(
        """
Esta encuesta no recolectó medidas del cuerpo (estatura, peso, posición del hombro ni talla). Sin ellas no se
pueden entrenar los modelos A y B, así que **la comparación experimental A vs B queda para la siguiente fase**.
La encuesta con esas preguntas ya está lista ([instrumentos](https://github.com/armando4322-2/EquiFit/tree/main/instrumentos))
y la **herramienta de auditoría** de esta plataforma la procesa automáticamente.

Los resultados vienen de una muestra pequeña y por conveniencia, con autorreporte: describen a este grupo de la UPY
y no se generalizan a toda la población.
"""
    )
