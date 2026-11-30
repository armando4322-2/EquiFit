import streamlit as st

from equifit import ui

st.markdown("# Metodología y equipo")

st.markdown("### Preguntas de investigación")
st.markdown(
    """
| Tipo | Pregunta | Estado |
|---|---|---|
| Descriptiva | ¿Con qué frecuencia reportan molestias con el cinturón mujeres y hombres, y en qué zona del cuerpo? | Respondida en «Resultados» |
| Correlacional | ¿Se relaciona la posición de la banda (y la distancia al «estándar masculino») con la comodidad? | Posición de la banda: respondida. Distancia antropométrica: siguiente fase |
| Experimental | ¿Reduce la brecha de error entre grupos entrenar el modelo con proporciones del cuerpo femenino (Modelo B) frente al estándar (Modelo A)? | Siguiente fase: requiere medidas del cuerpo |
"""
)

st.markdown("### Fase 1: encuesta (realizada)")
st.markdown(
    """
**Diseño:** encuesta en línea en Google Forms, con autorreporte. Cada participante evaluó el cinturón de
seguridad del vehículo que usa con más frecuencia.
**Población:** estudiantes, docentes y personal de la Universidad Politécnica de Yucatán.
**Muestra:** no probabilística por conveniencia; 30 participantes (15 mujeres y 15 hombres), del 20 al 26 de
noviembre de 2026.

| Bloque | Qué registra |
|---|---|
| Datos generales | Género, rango de edad, relación con la UPY |
| Experiencia habitual | Licencia, frecuencia de viaje, asiento habitual, frecuencia de uso del cinturón, cambios en el uso por incomodidad, si el cinturón es regulable |
| Ajuste del cinturón | Comodidad y ajuste (escala 1 a 5), por dónde pasa la banda diagonal, dónde se siente molestia, comentario libre |

**Variable objetivo:** el cinturón «ajusta» si el promedio de comodidad y ajuste es 4 o más, la banda no pasa
sobre el cuello y no hay molestia en el cuello ni en el pecho o busto.

**Análisis:** proporciones por grupo con la prueba exacta de Fisher, escalas 1 a 5 con Mann-Whitney y comodidad
según la posición de la banda con Kruskal-Wallis (α = 0.05), en Python (pandas y SciPy).
"""
)

st.markdown("### Fase 2: auditoría A vs B (siguiente)")
st.markdown(
    "Para entrenar los modelos hacen falta medidas del cuerpo que la encuesta de la fase 1 no incluyó. La encuesta "
    "de la fase 2 agrega estatura, peso, posición del hombro respecto al anclaje, talla de playera o blusa y largo de "
    "camisas, sin necesidad de cinta métrica. Sus respuestas se cargan directamente en la herramienta de auditoría."
)
c1, c2, c3 = st.columns(3)
with c1:
    with st.container(border=True):
        st.markdown("**Variable independiente**")
        st.markdown("Qué datos ve el modelo: Versión A (estatura y peso) o Versión B (+ posición del hombro, talla de playera o blusa y largo de torso).")
with c2:
    with st.container(border=True):
        st.markdown("**Variables dependientes**")
        st.markdown("Exactitud global (accuracy), tasa de error por grupo, falso «seguro» y métricas de equidad.")
with c3:
    with st.container(border=True):
        st.markdown("**Controles**")
        st.markdown("Mismo algoritmo, mismos hiperparámetros, misma partición de entrenamiento y prueba.")

st.markdown("### Ética")
st.markdown(
    """
- Consentimiento informado y participación 100 % voluntaria.
- Sin nombres ni correos en las respuestas: cada persona se identifica solo con un folio.
- No se piden datos de salud ni información íntima.
- El sistema se usa para auditar datos y promover seguridad vial inclusiva, nunca para clasificar personas.
"""
)

st.markdown("### Privacidad y seguridad de los datos")
st.markdown(
    """
- **Solo resultados agregados en público.** Esta plataforma muestra conteos y porcentajes por grupo; las
  respuestas individuales nunca se publican ni se suben al repositorio. Las categorías con muy pocas personas
  se agrupan para que nadie sea identificable, y los comentarios libres se resumen por tema, sin citarlos.
- **Dónde viven los datos:** en una carpeta institucional con acceso solo para el equipo y verificación en dos pasos.
- **Carga de archivos solo en la copia local** del equipo; la versión en línea no acepta datos de participantes.
- **Derechos de las personas:** cualquier participante puede pedir ver, corregir o retirar sus datos con su folio.
"""
)

st.markdown("### Limitaciones")
st.markdown(
    """
- Muestra pequeña (15 por grupo) y por conveniencia: los resultados describen a este grupo de la UPY y no se
  generalizan a toda la población. Con esta muestra, solo las diferencias grandes alcanzan significancia.
- Autorreporte sobre vehículos distintos: cada persona evaluó su vehículo habitual, así que el modelo de auto,
  la posición del asiento y la regulación del anclaje varían entre participantes.
- La mayoría viaja como copiloto (22 de 30) y es estudiante de 18 a 24 años.
- La comodidad es subjetiva; por eso se combina con preguntas concretas sobre la posición de la banda y la zona de molestia.
- La fase 1 no midió el cuerpo, así que todavía no se puede probar la hipótesis experimental A vs B.
"""
)

st.markdown("### Más allá del cinturón")
st.markdown(
    "El método es el mismo para cualquier producto: medir a quienes lo usan, comparar un modelo entrenado "
    "con el «estándar» contra uno que incluye a todas las personas, y auditar dónde falla cada uno. "
    "Asientos, equipo de protección, herramientas, dispositivos médicos o tallas de uniformes son "
    "candidatos naturales."
)

st.markdown("### Equipo")
st.markdown(
    """
**Equipo 2 · TSU en Ciencia de Datos 3°B · Universidad Politécnica de Yucatán**
Ivanna Núñez Hernández · Luisa Fernanda Trochez Rodríguez · Camila Berenice Borrego Ayala ·
Jesse Velázquez Rojas · Armando Karin Molina Marrufo

Docente: Omar Adrián Ortiz Monzón · Asignatura: Proyecto Integrador I
"""
)
st.link_button("Código fuente en GitHub", ui.REPO_URL)
