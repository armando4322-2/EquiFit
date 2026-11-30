<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/logo/EquiFit_horizontal_claro.svg">
  <img src="docs/logo/EquiFit_horizontal_color.svg" alt="EquiFit" width="420">
</picture>

**Auditoría de sesgo antropométrico en sistemas de seguridad pasiva mediante aprendizaje automático**

Un sistema que mide cuánto se equivoca un modelo de IA cuando los datos de diseño dejan fuera a las mujeres.
Caso piloto: el cinturón de seguridad vehicular.

[**Plataforma**](https://equifit.streamlit.app) · [**Resultados**](#resultados) · [Página del proyecto](https://armando4322-2.github.io/EquiFit/) · [Cómo ejecutarlo](#ejecutar-en-tu-computadora)

![Python](https://img.shields.io/badge/Python-3.10%2B-2a78d6) ![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-eb6834) ![scikit-learn](https://img.shields.io/badge/scikit--learn-Random%20Forest-142029) ![Licencia MIT](https://img.shields.io/badge/licencia-MIT-6250d6)

*Universidad Politécnica de Yucatán · TSU en Ciencia de Datos 3°B · InnovaFest Mérida 2026*

</div>

---

## El problema

Gran parte de los productos se diseñan con las proporciones del cuerpo masculino como «estándar universal». El maniquí de choque más usado, el Hybrid III, se modeló en 1978 a partir de un hombre de 1.75 m y 77 kg; la versión femenina es, en esencia, una versión reducida del mismo cuerpo.

La consecuencia es medible: en choques frontales, las mujeres con cinturón tuvieron **73 % más probabilidad de lesión grave** que los hombres con cinturón, aun controlando la severidad del choque, la estatura, el índice de masa corporal y el año del vehículo ([Universidad de Virginia, 2019](https://archive.news.virginia.edu/content/study-new-cars-are-safer-women-most-likely-suffer-injury/)).

Cuando los datos no describen a alguien, ni el producto ni los modelos de IA entrenados con esos datos lo atienden igual. A esto se le llama **brecha de datos de género**.

## Resultados

Encuestamos a **30 personas de la Universidad Politécnica de Yucatán (15 mujeres y 15 hombres)**, del 20 al 26 de noviembre de 2026, sobre cómo les queda el cinturón del vehículo que usan con más frecuencia.

| Indicador | Mujeres | Hombres | Prueba exacta de Fisher |
|---|:---:|:---:|:---:|
| **Sintió presión en el pecho o busto** | **6 de 15** | **0 de 15** | **p = 0.017** |
| La banda le cruza o le molesta en el cuello | 7 de 15 | 3 de 15 | p = 0.245 |
| Sintió alguna molestia | 10 de 15 | 4 de 15 | p = 0.066 |
| Ha modificado el uso del cinturón por incomodidad | 11 de 15 | 9 de 15 | p = 0.700 |
| El cinturón le ajusta bien (regla del estudio) | 5 de 15 | 7 de 15 | p = 0.710 |

- **La presión en el pecho o busto aparece solo en mujeres**, y es la única diferencia significativa con esta muestra.
- **La banda solo cruzó el cuello de mujeres** (4 de 15, ningún hombre).
- **La posición de la banda se relaciona con la comodidad:** sobre el cuello, 2.0 de 5; sobre el centro del hombro, 4.0 (Kruskal-Wallis, p = 0.004).
- **La comodidad general es parecida** en ambos grupos (3.27 contra 3.53; Mann-Whitney, p = 0.569): un promedio esconde que la molestia se concentra en zonas distintas del cuerpo.
- **20 de 30 personas han modificado cómo usan el cinturón** por incomodidad; 12 lo han pasado bajo el brazo o tras la espalda.

Con 15 personas por grupo, solo las diferencias grandes alcanzan significancia. Los resultados describen a este grupo y no se generalizan a toda la población. Gráficas y detalle en la página **Resultados** de la plataforma.

**Qué falta:** esta encuesta no recolectó medidas del cuerpo, así que la comparación experimental A vs B queda para la siguiente fase. La encuesta con esas preguntas ya está lista en [`instrumentos/`](instrumentos/).

Los resultados publicados son solo agregados ([`resultados/encuesta_2026.json`](resultados/encuesta_2026.json)), generados con [`scripts/resultados_encuesta.py`](scripts/resultados_encuesta.py). Las respuestas individuales nunca se suben al repositorio.

## La solución

EquiFit es una interfaz web que funciona como **sistema de auditoría de datos**. Entrena el mismo algoritmo dos veces con los mismos participantes y solo cambia qué medidas ve:

| Medida | Modelo A · estándar | Modelo B · inclusivo |
|---|:---:|:---:|
| Estatura | ✅ | ✅ |
| Peso | ✅ | ✅ |
| Hombro respecto al anclaje del cinturón (arriba, misma altura, un poco abajo, muy abajo) | — | ✅ |
| Talla de playera o blusa (XS a XXL) | — | ✅ |
| Largo de camisas en su talla (cortas, bien, largas) | — | ✅ |

Ambos predicen si el cinturón **ajusta bien (1)** o **no ajusta / genera molestia (0)**. Si el Modelo B se equivoca menos con las mujeres, la diferencia viene exactamente de los datos que antes faltaban.

> El cinturón es nuestra prueba de campo, pero el método sirve para auditar cualquier producto o servicio que se ajusta al cuerpo: asientos, equipo de protección, herramientas, dispositivos médicos, uniformes, mobiliario.

<p align="center"><img src="docs/img/auditoria.jpg" alt="Pantalla de auditoría A vs B" width="88%"></p>

## Qué hace la plataforma

| Página | Para qué sirve |
|---|---|
| **Resultados** | Los resultados reales de la encuesta, con gráficas y pruebas estadísticas. |
| **Auditoría A vs B** | Exactitud global, error por grupo, tasa de **falso «seguro»** (cuántas veces el modelo aprueba un cinturón que no ajusta) y métricas de equidad. Incluye un **escenario histórico** que entrena con muy pocas mujeres. |
| **Exploración de datos** | Responde la pregunta descriptiva (frecuencia de molestias por grupo) y la correlacional (distancia al «estándar masculino» vs. incomodidad, con Spearman o Pearson según normalidad). |
| **Pruébalo tú** | La persona contesta como en la encuesta y ve si los dos modelos coinciden. |
| **Cargar datos** | Sube los datos de campo (un archivo o los tres instrumentos por separado, unidos por `folio`). Todo se recalcula. |
| **Metodología y equipo** | Diseño experimental, ética y limitaciones. |

<p align="center"><img src="docs/img/simulador.jpg" alt="Pantalla Pruébalo tú" width="88%"></p>

## Diseño experimental (fase 2)

**Pregunta de investigación (aplicada / experimental):** ¿Reduce la brecha de error entre mujeres y hombres entrenar el modelo de ajuste con variables antropométricas femeninas (torso, hombro y busto), frente a entrenarlo solo con el dataset basado en el estándar masculino?

- **Variable independiente:** qué variables ve el modelo (versión A o B).
- **Variables dependientes:** exactitud global (accuracy), tasa de error por grupo, falso «seguro» y métricas de equidad.
- **Controles:** mismo algoritmo (Random Forest), mismos hiperparámetros, misma partición estratificada 70/30.
- **Variable objetivo:** ajusta (1) si el promedio Likert de comodidad y ajuste es ≥ 4 **y** la lista de cotejo no marca corte en el cuello ni presión en el busto; si no, 0. La regla se fijó antes de recolectar.

### Por qué repetimos el experimento

Con la meta de 30 mujeres + 30 hombres, cada partición deja ~9 mujeres en la prueba: el azar puede pesar más que el efecto. EquiFit repite el experimento en varias particiones (A y B **siempre comparten la misma**) y reporta promedio, variación y en qué porcentaje de repeticiones ganó B. Si la diferencia no es concluyente, la app lo dice.

### Por qué no usamos la paridad demográfica como meta

La paridad demográfica pide que el modelo diga «ajusta» igual de seguido a mujeres y hombres. Si el cinturón realmente les ajusta peor a las mujeres, un modelo honesto **debe** decirlo más seguido; forzar la paridad escondería el problema. Por eso priorizamos el error por grupo y el falso «seguro», que comparan la predicción contra lo que de verdad pasó. La métrica se muestra, con esta explicación.

## Sobre los datos

> **La auditoría A vs B de la plataforma usa un ejemplo con datos sintéticos** hasta completar la fase de medidas del cuerpo. Cada pantalla lo indica. Los resultados de la encuesta son reales.

Los datos sintéticos tienen exactamente el esquema de nuestros instrumentos (encuesta, preguntas sobre el cuerpo y lista de cotejo). Sus supuestos están documentados en [`equifit/data.py`](equifit/data.py): distribuciones de referencia para población adulta y un anclaje de cinturón regulable pensado para un hombre promedio. Sirven para que el sistema de auditoría funcione y se pueda revisar antes de tener los datos reales.

Con los datos simulados (300 participantes, 15 repeticiones), el Modelo B baja el error en mujeres de ~38 % a ~30 % y gana en el 87 % de las repeticiones. Con 100 o 200 participantes la diferencia ya no es concluyente: las preguntas sin cinta métrica son menos precisas, así que la muestra tiene que ser grande.

### Formato para cargar los datos reales

Descarga [`datos/plantilla_equifit.csv`](datos/plantilla_equifit.csv). Columnas:

| Columna | Instrumento | Valores |
|---|---|---|
| `folio` | Todos | P001, P002… (sin nombres) |
| `genero` | Encuesta | Mujer / Hombre (acepta F, M, H, femenino, masculino) |
| `estatura_cm`, `peso_kg` | Encuesta | números |
| `hombro_vs_anclaje` | Encuesta | 1 arriba · 2 misma altura · 3 un poco abajo · 4 muy abajo |
| `talla_superior` | Encuesta | 1 XS · 2 S · 3 M · 4 L · 5 XL · 6 XXL o más |
| `largo_camisas` | Encuesta | 1 cortas · 2 bien · 3 largas |
| `likert_comodidad`, `likert_ajuste` | Encuesta | 1 a 5 |
| `cuello_corta`, `anclaje_adecuado`, `presion_busto` | Lista de cotejo | 1 = sí, 0 = no |

Acepta CSV con coma o punto y coma (Excel en español) y archivos `.xlsx`. También reconoce directamente el CSV que exporta la encuesta en línea de Google Forms ([`instrumentos/`](instrumentos/)) y lo convierte sola. La app valida rangos y avisa qué filas descartó.

## Ejecutar en tu computadora

```bash
git clone https://github.com/armando4322-2/EquiFit.git
cd EquiFit
python -m venv .venv
# Windows: .venv\Scripts\activate    ·    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Se abre en `http://localhost:8501`.

Auditoría desde la terminal, sin interfaz:

```bash
python scripts/auditoria.py                          # datos simulados
python scripts/auditoria.py datos/campo.csv          # datos reales
python scripts/auditoria.py --historico 0.15         # entrenamiento con 15 % de mujeres
```

Pruebas:

```bash
pip install pytest && pytest -q
```

## Estructura

```
EquiFit/
├── app.py                 # Punto de entrada de Streamlit
├── vistas/                # Páginas del dashboard
├── equifit/
│   ├── config.py          # Variables de A y B, hiperparámetros, regla del objetivo
│   ├── data.py            # Simulación, validación y carga de datos
│   ├── model.py           # Experimento A vs B y repeticiones pareadas
│   ├── metrics.py         # Métricas de desempeño y equidad
│   ├── analysis.py        # Preguntas descriptiva y correlacional
│   └── ui.py              # Estado, caché, estilos y gráficas
├── scripts/
│   ├── auditoria.py           # Auditoría por terminal
│   └── resultados_encuesta.py # Genera los resultados agregados de la encuesta
├── resultados/            # Resultados agregados publicados (sin datos individuales)
├── datos/                 # Plantilla y ejemplo simulado (nunca datos crudos)
├── instrumentos/          # Formularios de Google (consentimiento y encuesta) y su guía
├── docs/                  # Página del proyecto (GitHub Pages) y códigos QR
└── tests/                 # Pruebas automáticas
```

## Privacidad y seguridad

EquiFit maneja medidas corporales de personas reales, así que la privacidad es parte del diseño, no un agregado.

| Riesgo | Control |
|---|---|
| Identificar a una persona por sus medidas | Solo folios; sin nombres, correos ni matrícula. Resultados públicos solo agregados por grupo |
| Que los datos salgan del equipo | La plataforma pública **no acepta archivos** y solo publica resultados agregados. Las respuestas individuales se analizan en la copia local |
| Fuga desde el repositorio | `.gitignore` bloquea todo `datos/` salvo plantilla y ejemplo; sin credenciales en el código |
| Archivos maliciosos o pesados | Carga limitada a 5 MB, solo `.csv` y `.xlsx`, validación de columnas y rangos |
| Fórmulas ocultas en CSV exportados | Las descargas neutralizan celdas que empiezan con `=`, `+`, `-` o `@` |
| Datos que quedan en memoria del servidor | Caché con caducidad de 1 hora y límite de entradas |

Para reportar un problema de seguridad, consulta [SECURITY.md](SECURITY.md).

## Ética

- Consentimiento informado firmado; participación 100 % voluntaria.
- Sin nombres, correos ni datos personales: cada participante es un folio.
- Solo medidas antropométricas externas; no se piden datos de salud ni información íntima.
- **Los datos de campo nunca se suben a este repositorio.**
- El sistema sirve para auditar datos y promover seguridad vial inclusiva, nunca para clasificar personas.

## Limitaciones

- Muestra pequeña (15 por grupo) y por conveniencia: los resultados no se generalizan a toda la población.
- Autorreporte sobre vehículos distintos: cada persona evaluó su vehículo habitual, así que el modelo de auto, la posición del asiento y la regulación del anclaje varían.
- La mayoría viaja como copiloto y es estudiante de 18 a 24 años.
- La comodidad es subjetiva; por eso se combina con preguntas concretas sobre la posición de la banda y la zona de molestia.
- La primera fase no midió el cuerpo, así que la hipótesis experimental A vs B sigue pendiente.

## Equipo

**Equipo 2 · TSU en Ciencia de Datos 3°B · Universidad Politécnica de Yucatán**

- Ivanna Núñez Hernández
- Luisa Fernanda Trochez Rodríguez
- Camila Berenice Borrego Ayala
- Jesse Velázquez Rojas
- Armando Karin Molina Marrufo

Docente: Omar Adrián Ortiz Monzón · Asignatura: Proyecto Integrador I

## Fuentes

- Universidad de Virginia (2019). *Study: New Cars Are Safer, But Women Most Likely to Suffer Injury.* Sobre Forman et al., *Traffic Injury Prevention*. [Enlace](https://archive.news.virginia.edu/content/study-new-cars-are-safer-women-most-likely-suffer-injury/)
- Manufacturing.net. *Crash Dummies Used in Car Safety Tests Are Still Modeled After Men Despite Higher Risks for Women.* [Enlace](https://www.manufacturing.net/safety/news/22943982/crash-dummies-used-in-car-safety-tests-are-still-modeled-after-men-despite-higher-risks-for-women)

## Licencia

[MIT](LICENSE)
