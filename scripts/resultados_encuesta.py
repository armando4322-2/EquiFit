"""Genera los resultados AGREGADOS de la encuesta real (sin datos individuales).

Uso (local, con el Excel que exporta Google Forms):
    python scripts/resultados_encuesta.py ruta/EquiFit_Respuestas_de_la_encuesta.xlsx

Escribe resultados/encuesta_2026.json, que es lo único que se publica. El Excel
con las respuestas individuales NUNCA se sube al repositorio: el consentimiento
prometió publicar solo resultados agrupados.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
from scipy import stats

SALIDA = Path(__file__).resolve().parents[1] / "resultados" / "encuesta_2026.json"
GRUPOS = ["Mujer", "Hombre"]
BANDA = [
    "Sobre el cuello",
    "Entre el cuello y el hombro",
    "Sobre el centro del hombro",
    "En el borde del hombro o sobre el brazo",
]


def columna(df: pd.DataFrame, inicio: str) -> pd.Series:
    coincidencias = [c for c in df.columns if str(c).startswith(inicio)]
    if not coincidencias:
        raise SystemExit(f"No encontré la pregunta que empieza con «{inicio}».")
    return df[coincidencias[0]]


def preparar(df: pd.DataFrame) -> pd.DataFrame:
    d = pd.DataFrame({
        "genero": columna(df, "Género"),
        "comodidad": columna(df, "¿Qué tan cómodo").astype(int),
        "ajuste": columna(df, "¿Qué tan bien").astype(int),
        "banda": columna(df, "¿Por dónde pasó"),
        "molestia": columna(df, "¿Dónde sentiste").fillna(""),
        "conductas": columna(df, "Por incomodidad").fillna(""),
        "uso": columna(df, "¿Con qué frecuencia usas"),
        "regulable": columna(df, "El vehículo que más"),
        "lugar": columna(df, "¿En qué lugar"),
        "edad": columna(df, "Rango de edad"),
        "rol": columna(df, "¿Cuál es tu relación"),
        "comentario": columna(df, "¿Algo más").fillna("").astype(str).str.strip(),
    })
    # Categorías con muy pocas personas se agrupan para que nadie sea identificable.
    d["edad"] = d.edad.where(d.edad.isin(["18 a 20 años", "21 a 24 años"]), "25 años o más")
    d["rol"] = d.rol.where(d.rol.eq("Estudiante"), "Docentes y personal")
    d["lugar"] = d.lugar.where(d.lugar.eq("Copiloto"), "Conductor(a) o asiento trasero")
    d["likert"] = d[["comodidad", "ajuste"]].mean(axis=1)
    # Misma regla de la variable objetivo del protocolo, con lo que pregunta esta versión:
    # cuello = la banda pasa sobre el cuello o la persona sintió molestia en el cuello.
    d["cuello_corta"] = d.banda.eq("Sobre el cuello") | d.molestia.str.contains("Cuello")
    d["presion_busto"] = d.molestia.str.contains("Pecho o busto")
    d["alguna_molestia"] = ~d.molestia.str.contains("ninguna parte")
    d["ajusta"] = (d.likert >= 4) & ~d.cuello_corta & ~d.presion_busto
    d["conducta_insegura"] = ~d.conductas.eq("Ninguna")
    d["bajo_brazo_o_espalda"] = d.conductas.str.contains("debajo del brazo|detrás de la espalda")
    d["separa_del_cuello"] = d.conductas.str.contains("Separarla del cuello")
    d["usa_siempre"] = d.uso.eq("Siempre")
    return d


INDICADORES = {
    "presion_busto": "Sintió presión en el pecho o busto",
    "cuello_corta": "La banda le cruza o le molesta en el cuello",
    "alguna_molestia": "Sintió alguna molestia",
    "conducta_insegura": "Ha modificado el uso del cinturón por incomodidad",
    "bajo_brazo_o_espalda": "Ha pasado la banda bajo el brazo o tras la espalda",
    "ajusta": "El cinturón le ajusta bien (regla del estudio)",
    "usa_siempre": "Usa siempre el cinturón",
}


def comentarios(serie: pd.Series) -> dict:
    """Temas de los comentarios libres. Solo conteos: nunca se publica el texto."""
    texto = serie.str.lower()
    con_contenido = texto.ne("") & ~texto.isin(["no", "ninguno", "nada", "n/a"])
    cuello = texto.str.contains("cuello")
    return {
        "escritos": int(con_contenido.sum()),
        "cuello": int(cuello.sum()),
        "se_sale_del_hombro": int(texto.str.contains("salir del hombro|se me iba a salir").sum()),
        "pide_ajustar_altura": int(texto.str.contains("altura").sum()),
        "le_quedo_bien": int((texto.str.contains("bien|cómodo|comodo|firme") & ~cuello).sum()),
    }


def main(ruta: str) -> None:
    d = preparar(pd.read_excel(ruta, sheet_name=0))
    por = {g: d[d.genero == g] for g in GRUPOS}
    n = {g: len(por[g]) for g in GRUPOS}

    indicadores = []
    for clave, texto in INDICADORES.items():
        a, b = (int(por[g][clave].sum()) for g in GRUPOS)
        p = stats.fisher_exact([[a, n["Mujer"] - a], [b, n["Hombre"] - b]]).pvalue
        indicadores.append({"clave": clave, "texto": texto,
                            "Mujer": a, "Hombre": b, "p_fisher": round(float(p), 4)})

    likert = []
    for clave, texto in (("comodidad", "Comodidad del cinturón"), ("ajuste", "Ajuste del cinturón")):
        u = stats.mannwhitneyu(por["Mujer"][clave], por["Hombre"][clave], alternative="two-sided")
        likert.append({
            "clave": clave, "texto": texto,
            "media": {g: round(float(por[g][clave].mean()), 2) for g in GRUPOS},
            "mediana": {g: float(por[g][clave].median()) for g in GRUPOS},
            "distribucion": {g: [int((por[g][clave] == k).sum()) for k in range(1, 6)] for g in GRUPOS},
            "p_mann_whitney": round(float(u.pvalue), 4),
        })

    kw = stats.kruskal(*[d[d.banda == b].comodidad for b in BANDA if (d.banda == b).any()])
    banda = {
        "categorias": BANDA,
        "por_genero": {g: [int((por[g].banda == b).sum()) for b in BANDA] for g in GRUPOS},
        "comodidad_media": [round(float(d[d.banda == b].comodidad.mean()), 2) if (d.banda == b).any() else None
                            for b in BANDA],
        "n": [int((d.banda == b).sum()) for b in BANDA],
        "p_kruskal": round(float(kw.pvalue), 4),
    }

    resultado = {
        "titulo": "Encuesta EquiFit 2026",
        "fechas": [str(pd.to_datetime(columna(pd.read_excel(ruta, sheet_name=0), "Marca temporal")).min().date()),
                   str(pd.to_datetime(columna(pd.read_excel(ruta, sheet_name=0), "Marca temporal")).max().date())],
        "n": n,
        "n_total": int(len(d)),
        "perfil": {
            "edad": d.edad.value_counts().to_dict(),
            "rol": d.rol.value_counts().to_dict(),
            "lugar": d.lugar.value_counts().to_dict(),
            "regulable": d.regulable.value_counts().to_dict(),
        },
        "indicadores": indicadores,
        "likert": likert,
        "banda": banda,
        "comentarios": comentarios(d.comentario),
        "global": {
            "conducta_insegura": int(d.conducta_insegura.sum()),
            "bajo_brazo_o_espalda": int(d.bajo_brazo_o_espalda.sum()),
            "usa_siempre": int(d.usa_siempre.sum()),
        },
    }
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Resultados agregados escritos en {SALIDA}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
