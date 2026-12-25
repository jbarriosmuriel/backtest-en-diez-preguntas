"""Figura 1 del artículo 4: 1.000 reglas probadas y lo que aprueba un corte del 5 %.

Uso:  python figura.py          (necesita matplotlib)
Guarda la figura castellana junto a este script. Los textos en inglés están preparados;
para generarla, llamar a dibujar("en").
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

AQUI = Path(__file__).resolve().parent
VERDE, ROJO, GRIS, TITULO, CLARO = "#005959", "#990000", "#666666", "#333333", "#d9d9d9"

# Supuestos de la cuenta
BUENAS, MALAS, POTENCIA, CORTE = 10, 990, 0.8, 0.05
BUENAS_APROBADAS = round(BUENAS * POTENCIA)      # 8
FALSAS_APROBADAS = round(MALAS * CORTE + 0.01)   # 49,5 -> 50
APROBADAS = BUENAS_APROBADAS + FALSAS_APROBADAS  # 58

TEXTOS = {
    "es": dict(
        fichero="figura-1-es.png",
        titulo=f"De {APROBADAS} reglas aprobadas, unas {FALSAS_APROBADAS} no valen nada",
        sub="1.000 analistas, con una regla cada uno. Cada cuadro es una regla.",
        sub2="Supuestos: funcionan 10; listón del 5 %; una buena pasa 8 de cada 10 veces.",
        todas="Las 1.000 reglas",
        zoom=f"Las {APROBADAS} aprobadas, de cerca",
        falsas=f"{FALSAS_APROBADAS} falsas: no valen nada y pasan por suerte",
        buenas=f"{BUENAS_APROBADAS} buenas",
        perdidas=f"{BUENAS - BUENAS_APROBADAS} buenas que no pasan",
        resto="940 sin ventaja, rechazadas",
    ),
    "en": dict(
        fichero="figure-1-en.png",
        titulo=f"Of {APROBADAS} approved rules, about {FALSAS_APROBADAS} are worthless",
        sub="1,000 analysts, with one rule each. Each square is one rule.",
        sub2="Assumptions: 10 work; a 5% bar; a good rule passes 8 times out of 10.",
        todas="All 1,000 rules",
        zoom=f"The {APROBADAS} approved ones, up close",
        falsas=f"{FALSAS_APROBADAS} false: worthless, approved by luck",
        buenas=f"{BUENAS_APROBADAS} good",
        perdidas=f"{BUENAS - BUENAS_APROBADAS} good ones that fail",
        resto="940 with no edge, rejected",
    ),
}


def letra(tamano, negrita=False):
    nombre = "lmroman10-bold.otf" if negrita else "lmroman10-regular.otf"
    ruta = Path("/usr/share/texmf/fonts/opentype/public/lm") / nombre
    if ruta.exists():
        return fm.FontProperties(fname=str(ruta), size=tamano)
    return fm.FontProperties(family=["Latin Modern Roman", "cmr10", "DejaVu Serif"], size=tamano,
                             weight="bold" if negrita else "normal")


def cuadro(ax, x, y, tipo, lado=0.82):
    estilo = {"falsa": dict(fc=ROJO, ec="none"), "buena": dict(fc=VERDE, ec="none"),
              "perdida": dict(fc="white", ec=VERDE, lw=1.6), "resto": dict(fc=CLARO, ec="none")}[tipo]
    ax.add_patch(Rectangle((x, y), lado, lado, **estilo))


def dibujar(idioma="es"):
    t = TEXTOS[idioma]
    # 7 pulgadas de ancho a 200 ppp: al mostrarla a 700 px, 1 punto de letra ocupa unos 1,4 px
    ancho, alto = 7.0, 6.0
    fig = plt.figure(figsize=(ancho, alto), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    columnas, filas = 50, 20
    margen = 1.2
    total_x = columnas + 2 * margen
    total_y = total_x * alto / ancho
    ax.set(xlim=(-margen, columnas + margen), ylim=(total_y, 0))
    ax.axis("off")

    def texto(x, y, s, tamano, color=TITULO, negrita=False, **kw):
        ax.text(x, y, s, fontproperties=letra(tamano, negrita), color=color, va="center", **kw)

    texto(0, 2.0, t["titulo"], 17, negrita=True)
    texto(0, 4.5, t["sub"], 11.5, GRIS)
    texto(0, 6.4, t["sub2"], 11.5, GRIS)

    # Todas las reglas, rellenas por columnas: primero las aprobadas
    tipos = (["buena"] * BUENAS_APROBADAS + ["falsa"] * FALSAS_APROBADAS
             + ["perdida"] * (BUENAS - BUENAS_APROBADAS))
    tipos += ["resto"] * (BUENAS + MALAS - len(tipos))
    y0 = 10.6
    texto(0, y0 - 1.3, t["todas"], 11.5, negrita=True)
    for i, tipo in enumerate(tipos):
        c, f = divmod(i, filas)
        cuadro(ax, c, y0 + f, tipo)

    y1 = y0 + filas + 1.5
    cuadro(ax, 0, y1 - 0.55, "perdida", 1.1)
    texto(1.8, y1, t["perdidas"], 11, VERDE)
    cuadro(ax, 22.0, y1 - 0.55, "resto", 1.1)
    texto(23.8, y1, t["resto"], 11, GRIS)

    # Las aprobadas, ampliadas: dos filas de 29
    y2 = y1 + 3.6
    texto(0, y2, t["zoom"], 13, negrita=True)
    paso = columnas / 29
    for i in range(APROBADAS):
        c, f = divmod(i, 2)
        tipo = "buena" if i < BUENAS_APROBADAS else "falsa"
        cuadro(ax, c * paso, y2 + 1.8 + f * paso, tipo, paso * 0.85)
    y3 = y2 + 1.8 + 2 * paso + 1.3
    texto(0, y3, t["buenas"], 12, VERDE, True)
    texto(columnas, y3, t["falsas"], 12, ROJO, True, ha="right")

    fig.savefig(AQUI / t["fichero"], dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    dibujar("es")
