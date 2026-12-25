"""Figura 1 del artículo 3: cuánto Sharpe da la suerte según los años de datos.

Uso:  python figura.py          (necesita numpy y matplotlib)
Guarda la figura en castellano y en inglés junto a este script.
"""
from math import sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np

AQUI = Path(__file__).resolve().parent
VERDE, ROJO, GRIS, TITULO, EJES = "#005959", "#990000", "#737373", "#4d4d4d", "#666666"

SEMILLA, DIAS_AL_ANIO, ANIOS = 42, 252, 10
N_DIAS = ANIOS * DIAS_AL_ANIO
CORTES = np.arange(63, N_DIAS + 1, 21)          # cada mes, desde los tres meses


def sharpes_acumulados(rendimientos):
    """Sharpe anual de cada regla si el backtest acabara en cada corte."""
    suma, cuadrados = rendimientos.cumsum(axis=1), (rendimientos**2).cumsum(axis=1)
    media = suma[:, CORTES - 1] / CORTES
    varianza = (cuadrados[:, CORTES - 1] - CORTES * media**2) / (CORTES - 1)
    return media / np.sqrt(varianza) * sqrt(DIAS_AL_ANIO)


def liston(dias):
    """Lo que solo supera el 5 % de las reglas sin ventaja: cuantil 95 de una t de Student entre la raíz de los años."""
    z, v = 1.6449, dias - 1
    t = z + (z**3 + z) / (4 * v) + (5 * z**5 + 16 * z**3 + 3 * z) / (96 * v**2)
    return t / np.sqrt(dias / DIAS_AL_ANIO)


TEXTOS = {
    "es": dict(
        fichero="figura-1-sharpe-suerte-es.png", coma=",",
        titulo="Con pocos años, la suerte da un Sharpe excelente",
        sub="Cien reglas que no valen nada. En rojo, las {n} que llegaban a 1 con un año",
        verde="En verde, el listón: solo el 5 % de las reglas\nsin ventaja pasa de ahí",
        uno="un Sharpe de 1", x="años de datos", y="Sharpe anual del backtest", anio="año", anios="años"),
    "en": dict(
        fichero="figure-1-sharpe-luck-en.png", coma=".",
        titulo="With few years, luck gives an excellent Sharpe ratio",
        sub="One hundred worthless rules. In red, the {n} that had reached 1 after one year",
        verde="In green, the bar: only 5% of the rules\nwith no edge go above it",
        uno="a Sharpe ratio of 1", x="years of data", y="Annual Sharpe ratio of the backtest", anio="year", anios="years"),
}


def letra(tamano, negrita=False):
    nombre = "lmroman10-bold.otf" if negrita else "lmroman10-regular.otf"
    ruta = Path("/usr/share/texmf/fonts/opentype/public/lm") / nombre
    if ruta.exists():
        return fm.FontProperties(fname=str(ruta), size=tamano)
    return fm.FontProperties(family=["Latin Modern Roman", "cmr10", "DejaVu Serif"], size=tamano,
                             weight="bold" if negrita else "normal")


def dibujar(idioma="es"):
    t = TEXTOS[idioma]
    # Las 100 primeras de las 100.000 reglas del cuaderno: misma semilla, mismos rendimientos
    curvas = sharpes_acumulados(np.random.default_rng(SEMILLA).standard_normal((100, N_DIAS)))
    al_anio = curvas[:, list(CORTES).index(DIAS_AL_ANIO)]
    rojas, anios = al_anio >= 1, CORTES / DIAS_AL_ANIO

    fig = plt.figure(figsize=(8.0, 5.4), dpi=200)
    ax = fig.add_axes([0.085, 0.1046, 0.89, 0.7602])
    ax.axhline(0, color="#d9d9d9", lw=1, zorder=0)
    ax.plot(anios, curvas[~rojas].T, color="#bdbdbd", lw=0.75, zorder=1)
    ax.plot(anios, curvas[rojas].T, color=ROJO, lw=1.0, alpha=0.88, zorder=2)
    ax.axhline(1, color=TITULO, lw=1.0, ls=(0, (6, 4)), zorder=3)
    ax.plot(anios, liston(CORTES), color=VERDE, lw=3.6, zorder=4)

    marcas = [(1, (2.42, 2.66), "right"), (5, (5.0, 1.50), "center"), (10, (9.98, 1.17), "right")]
    for a, (x, y), lado in marcas:
        v = float(liston(np.array(a * DIAS_AL_ANIO)))
        ax.plot(a, v, "o", ms=7, color=VERDE, mec="white", mew=1.1, zorder=6, clip_on=False)
        if a < 10:
            ax.plot([a, 2.2 if a == 1 else a], [v, 2.58 if a == 1 else 1.42], color=VERDE, lw=1.0, zorder=5)
        rotulo = f"{a} {t['anio'] if a == 1 else t['anios']}: {v:.2f}".replace(".", t["coma"])
        ax.text(3.13 if a == 1 else x, y, rotulo, color=VERDE, ha="right" if a == 1 else lado, va="bottom",
                fontproperties=letra(12.8, True), zorder=7)
    ax.text(4.35, 2.95, t["verde"], color=VERDE, va="top", linespacing=1.45, fontproperties=letra(12.0))
    ax.text(7.93, 1.07, t["uno"], color=TITULO, ha="right", va="bottom", fontproperties=letra(11.0))

    ax.set(xlim=(0, 10), ylim=(-3.4, 3.4), xticks=range(11), yticks=range(-3, 4))
    ax.set_yticks(range(-3, 4), [str(v).replace("-", "−") for v in range(-3, 4)])
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(color=TITULO)
    for e in ax.get_xticklabels() + ax.get_yticklabels():
        e.set_fontproperties(letra(10.8)); e.set_color(EJES)
    ax.set_xlabel(t["x"], fontproperties=letra(11.2), color=EJES, labelpad=7)
    ax.set_ylabel(t["y"], fontproperties=letra(11.2), color=EJES, labelpad=4)
    fig.text(0.085, 0.942, t["titulo"], fontproperties=letra(13.6, True), color=TITULO)
    fig.text(0.085, 0.891, t["sub"].format(n=int(rojas.sum())), fontproperties=letra(12.0), color=GRIS)
    fig.savefig(AQUI / t["fichero"], dpi=200, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    dibujar("es")
    dibujar("en")
