"""Figuras del artículo 5.

Figura 1: cuantas más reglas sin ventaja se prueban, más alto llega la mejor (tres búsquedas).
Figura 2: el Sharpe esperado de la mejor según las reglas probadas y los años de datos.
Figura 3: cada cuánto llega el azar a 1,12, con una sola regla y con la mejor de cien.

Uso:  python figura.py          (necesita numpy y matplotlib)
Guarda junto a este script las figuras en castellano y en inglés. Las letras son las de Latin Modern,
que viene con cualquier distribución de LaTeX; si no está, usa las de matplotlib.
"""
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

AQUI = Path(__file__).resolve().parent
VERDE, ROJO, GRIS, TITULO, CLARO, FONDO = "#005959", "#990000", "#666666", "#333333", "#d9d9d9", "#EBF5F5"

SEMILLA, ANIOS, DIAS = 42, 5, 252
SEMILLA_EJEMPLO = 102               # con ella, la mejor cae unas veces por debajo de la raya y otras por encima
REGLAS = (10, 100, 1000)
ERROR = 1 / np.sqrt(ANIOS)          # lo que mide un error estándar con cinco años: 0,447
ANALISTA = 1.12                     # el Sharpe que enseñó el analista


def errores_que_sube(n):
    """Máximo esperado de n normales independientes: cuántos errores estándar sube la mejor de media."""
    x = np.linspace(-10, 10, 4001)
    acumulada = np.array([NormalDist().cdf(v) for v in x])
    densidad = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
    return float(np.sum(x * n * densidad * acumulada**(n - 1)) * (x[1] - x[0]))


def sharpes(azar, n):
    """Sharpe anual de n reglas sin ventaja en una historia de cinco años de datos diarios."""
    r = azar.standard_normal((n, ANIOS * DIAS))
    return r.mean(axis=1) / r.std(axis=1, ddof=1) * np.sqrt(DIAS)


@lru_cache
def tres_busquedas():
    """Una búsqueda de cada tamaño. Son de ejemplo: el pie de la figura dice cómo se han elegido."""
    azar = np.random.default_rng(SEMILLA_EJEMPLO)
    return {n: np.sort(sharpes(azar, n)) for n in REGLAS}


def alturas_al_azar(x, techo, radio_x, radio_y, azar, intentos=6):
    """Altura al azar de cada punto entre el eje y la campana. De 6 sorteos se queda con el que menos se amontona."""
    alturas = np.zeros(len(x))
    hechos = []
    for i in azar.permutation(len(x)):
        margen = max(techo[i] - 2.6 * radio_y, 0)
        opciones = radio_y + margen * azar.uniform(0, 1, intentos)
        if hechos and margen:
            dx = (x[hechos] - x[i]) / radio_x
            dy = (alturas[hechos] - opciones[:, None]) / radio_y
            opciones = opciones[[np.argmax(np.min(dx**2 + dy**2, axis=1))]]
        alturas[i] = opciones[0]
        hechos.append(i)
    return alturas


TEXTOS_CAMPANAS = {
    "es": dict(
        fichero="figura-1-es.png", coma=",",
        titulo="Cuantas más reglas sin ventaja se prueban,\nmás alto llega la mejor",
        gris="Cada punto es una regla, situada según su Sharpe. La altura en la campana es al azar.",
        rojo="En rojo, la mejor de cada búsqueda, la única que se enseña.",
        paneles=("10 reglas", "100 reglas", "1.000 reglas"),
        esperado="Sharpe esperado", cuenta="{} × {} = {}", mejor="la mejor: {}",
        x="Sharpe anual, con cinco años de datos diarios",
    ),
    "en": dict(
        fichero="figure-1-en.png", coma=".",
        titulo="The more rules with no edge you test,\nthe higher the best one gets",
        gris="Each dot is a rule, placed by its Sharpe ratio. Its height inside the bell is random.",
        rojo="In red, the best one of each search, the only one that is shown.",
        paneles=("10 rules", "100 rules", "1,000 rules"),
        esperado="Expected Sharpe", cuenta="{} × {} = {}", mejor="the best: {}",
        x="Annual Sharpe ratio, with five years of daily data",
    ),
}

TEXTOS_TABLA = {
    "es": dict(
        fichero="figura-2-es.png", coma=",",
        titulo="El Sharpe que da la suerte, según las reglas\nprobadas y los años de datos",
        gris="Sharpe esperado de la mejor regla, si ninguna tiene ventaja.",
        rojo="En rojo, el caso del analista: cien reglas y cinco años.",
        reglas=("10", "100", "1.000", "10.000"), anios=("1 año", "3 años", "5 años", "10 años", "20 años"),
        x="Reglas probadas",
    ),
    "en": dict(
        fichero="figure-2-en.png", coma=".",
        titulo="The Sharpe ratio that luck gives, by rules\ntested and years of data",
        gris="Expected Sharpe ratio of the best rule, if none of them has an edge.",
        rojo="In red, the analyst's case: a hundred rules and five years.",
        reglas=("10", "100", "1,000", "10,000"), anios=("1 year", "3 years", "5 years", "10 years", "20 years"),
        x="Rules tested",
    ),
}

TEXTOS_COLAS = {
    "es": dict(
        fichero="figura-3-es.png", coma=",",
        titulo="Un Sharpe de 1,12 es raro en una sola regla\ny corriente en la mejor de cien",
        gris="Sharpe que da el azar cuando ninguna regla tiene ventaja.",
        rojo="En rojo, la parte que llega a 1,12 o más.",
        paneles=("Una sola regla", "La mejor de cien"), analista="el analista: 1,12", por_ciento="{} %",
        x="Sharpe anual, con cinco años de datos",
    ),
    "en": dict(
        fichero="figure-3-en.png", coma=".",
        titulo="A Sharpe ratio of 1.12 is rare in a single rule\nand common in the best of a hundred",
        gris="Sharpe ratio that chance gives when no rule has an edge.",
        rojo="In red, the part that reaches 1.12 or more.",
        paneles=("A single rule", "The best of a hundred"), analista="the analyst: 1.12", por_ciento="{}%",
        x="Annual Sharpe ratio, with five years of data",
    ),
}


@lru_cache
def buscar_fuente(nombre):
    """Dónde está la fuente en este ordenador, o None."""
    ruta = Path("/usr/share/texmf/fonts/opentype/public/lm") / nombre
    if not ruta.exists() and shutil.which("kpsewhich"):
        ruta = Path(subprocess.run(["kpsewhich", nombre], capture_output=True, text=True).stdout.strip() or "no-esta")
    return ruta if ruta.is_file() else None


def letra(tamano, negrita=False):
    ruta = buscar_fuente("lmroman10-bold.otf" if negrita else "lmroman10-regular.otf")
    if ruta:
        return fm.FontProperties(fname=str(ruta), size=tamano)
    return fm.FontProperties(family=["Latin Modern Roman", "cmr10", "DejaVu Serif"], size=tamano,
                             weight="bold" if negrita else "normal")


def en_texto(v, coma, decimales=2):
    return f"{v:.{decimales}f}".replace(".", coma).replace("-", "−")


def cabecera(fig, lineas):
    for y, s, tamano, color, negrita in lineas:
        fig.text(0.025, y, s, fontproperties=letra(tamano, negrita), color=color, va="top", linespacing=1.25)


def ejes_limpios(ax):
    for etiqueta in ax.get_xticklabels() + ax.get_yticklabels():
        etiqueta.set_fontproperties(letra(12))
        etiqueta.set_color(TITULO)
    ax.spines[["top", "right", "left"]].set_visible(False)


def dibujar_campanas(idioma="es"):
    t = TEXTOS_CAMPANAS[idioma]
    # 7 pulgadas de ancho a 200 ppp: al mostrarla a 700 px, 1 punto de letra ocupa unos 1,4 px
    ancho, alto = 7.0, 8.2
    caja = (0.03, 0.258, 0.945, 0.222)              # izquierda, separación entre paneles, ancho y alto
    izquierda, derecha, arriba = -1.62, 2.44, 1.10
    fig = plt.figure(figsize=(ancho, alto), dpi=200)
    cabecera(fig, ((0.984, t["titulo"], 17, TITULO, True), (0.896, t["gris"], 11.5, GRIS, False),
                   (0.866, t["rojo"], 11.5, ROJO, False)))
    azar = np.random.default_rng(SEMILLA)
    curva = np.linspace(izquierda, derecha, 600)

    def campana(v):
        return np.exp(-(v / ERROR)**2 / 2)

    for panel, n in enumerate(REGLAS):
        ax = fig.add_axes([caja[0], 0.603 - caja[1] * panel, caja[2], caja[3]])
        ax.set_xlim(izquierda, derecha)
        ax.set_ylim(0, arriba)
        por_punto = np.array([(derecha - izquierda) / (caja[2] * ancho * 72), arriba / (caja[3] * alto * 72)])

        x = tres_busquedas()[n]
        area = {10: 38, 100: 26, 1000: 9}[n]
        radio = np.sqrt(area) / 2 * por_punto
        techo = np.minimum(campana(x - 1.3 * radio[0]), campana(x + 1.3 * radio[0]))      # que quepa el punto entero
        y = alturas_al_azar(x, techo, *radio, azar)
        ax.fill_between(curva, campana(curva), color=FONDO, lw=0, zorder=1)
        ax.plot(curva, campana(curva), color=VERDE, lw=1.1, zorder=2)
        ax.scatter(x[:-1], y[:-1], s=area, color=VERDE, alpha=0.5 if n == 1000 else 0.72, linewidths=0, zorder=3)
        radio_rojo = np.sqrt(74) / 2 * por_punto
        y_rojo = max(y[-1], radio_rojo[1])
        ax.scatter(x[-1], y_rojo, s=74, color=ROJO, linewidths=0.8, edgecolors="white", zorder=6, clip_on=False)

        pasos = errores_que_sube(n)
        media = pasos * ERROR
        ax.plot([media, media], [0, 0.98], color=TITULO, lw=1.4, ls=(0, (4, 3)), zorder=4)
        ax.text(media + 0.045, 0.99, t["esperado"], fontproperties=letra(12, True), color=TITULO, va="top")
        ax.text(media + 0.045, 0.835, t["cuenta"].format(en_texto(pasos, t["coma"]), en_texto(ERROR, t["coma"], 3),
                                                        en_texto(media, t["coma"])),
                fontproperties=letra(12), color=TITULO, va="top")
        lado = max(media, x[-1]) + 0.16
        ax.annotate(t["mejor"].format(en_texto(x[-1], t["coma"])), (x[-1] + radio_rojo[0], y_rojo + 0.02), (lado, 0.40),
                    fontproperties=letra(12, True), color=ROJO, va="center",
                    arrowprops=dict(arrowstyle="-", color=ROJO, lw=0.9, shrinkA=2, shrinkB=1), zorder=5)
        ax.text(izquierda + 0.01, 0.99, t["paneles"][panel], fontproperties=letra(14, True), color=VERDE, va="top")

        marcas = np.arange(-1.5, 2.01, 0.5)
        ax.set_xticks(marcas, [en_texto(v, t["coma"], 1) if panel == 2 else "" for v in marcas])
        ax.set_yticks([])
        ejes_limpios(ax)
        ax.tick_params(length=4, color=GRIS)
        ax.spines["bottom"].set_color(GRIS)
        if panel == 2:
            ax.set_xlabel(t["x"], fontproperties=letra(12), color=TITULO, labelpad=6)

    fig.savefig(AQUI / t["fichero"], dpi=200, facecolor="white")
    return fig


def dibujar_tabla(idioma="es"):
    t = TEXTOS_TABLA[idioma]
    pasos = np.array([errores_que_sube(n) for n in (10, 100, 1000, 10_000)])
    valores = pasos[None, :] / np.sqrt(np.array([1, 3, 5, 10, 20]))[:, None]
    tono = LinearSegmentedColormap.from_list("verde", ["#EBF5F5", "#8fbcbc", VERDE])

    fig = plt.figure(figsize=(7.0, 5.7), dpi=200)
    cabecera(fig, ((0.975, t["titulo"], 17, TITULO, True), (0.845, t["gris"], 11.5, GRIS, False),
                   (0.800, t["rojo"], 11.5, ROJO, False)))
    ax = fig.add_axes([0.125, 0.02, 0.85, 0.645])
    for i, fila in enumerate(valores):
        for j, v in enumerate(fila):
            nivel = v / valores.max()
            ax.add_patch(plt.Rectangle((j + 0.02, i + 0.03), 0.96, 0.94, color=tono(nivel), lw=0, zorder=1))
            ax.text(j + 0.5, i + 0.52, en_texto(v, t["coma"]), fontproperties=letra(16, True), ha="center", va="center",
                    color="white" if nivel > 0.7 else "#111111", zorder=3)
    ax.add_patch(plt.Rectangle((1.02, 2.03), 0.96, 0.94, fill=False, edgecolor=ROJO, lw=3, zorder=4))
    ax.set_xlim(0, 4)
    ax.set_ylim(5, 0)
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xticks(np.arange(4) + 0.5, t["reglas"])
    ax.set_yticks(np.arange(5) + 0.5, t["anios"])
    ejes_limpios(ax)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(length=0)
    ax.set_xlabel(t["x"], fontproperties=letra(12, True), color=TITULO, labelpad=8)
    fig.savefig(AQUI / t["fichero"], dpi=200, facecolor="white")
    return fig


def dibujar_colas(idioma="es"):
    t = TEXTOS_COLAS[idioma]
    izquierda, derecha = -1.55, 2.25
    curva = np.linspace(izquierda, derecha, 1200)
    normal = NormalDist(0, ERROR)
    una = np.array([normal.pdf(v) for v in curva])
    por_debajo = np.array([normal.cdf(v) for v in curva])
    p = 1 - normal.cdf(ANALISTA)
    paneles = ((una, p, 1), (100 * una * por_debajo**99, 1 - (1 - p)**100, 0))      # la densidad y su cola

    ancho, alto = 7.0, 7.3
    fig = plt.figure(figsize=(ancho, alto), dpi=200)
    cabecera(fig, ((0.982, t["titulo"], 17, TITULO, True), (0.880, t["gris"], 11.5, GRIS, False),
                   (0.845, t["rojo"], 11.5, ROJO, False)))
    # los dos paneles van a la misma escala: su altura es proporcional a la de su eje
    techos, unidad = (1.15, 2.45), 0.186
    bases = (0.092 + unidad * techos[1] + 0.045, 0.092)
    for panel, (densidad, cola, decimales) in enumerate(paneles):
        ax = fig.add_axes([0.03, bases[panel], 0.945, unidad * techos[panel]])
        ax.set_xlim(izquierda, derecha)
        ax.set_ylim(0, techos[panel])
        ax.fill_between(curva, densidad, color=FONDO, lw=0, zorder=1)
        fuera = curva >= ANALISTA
        ax.fill_between(curva[fuera], densidad[fuera], color=ROJO, lw=0, zorder=2)
        ax.plot(curva, densidad, color=VERDE, lw=1.3, zorder=3)
        ax.plot([ANALISTA] * 2, [0, 0.78 if panel == 0 else techos[1] * 0.985], color=TITULO, lw=1.4, ls=(0, (4, 3)), zorder=4)
        ax.text(izquierda + 0.01, techos[panel] - 0.03, t["paneles"][panel], fontproperties=letra(14, True), color=VERDE, va="top")
        ax.text(ANALISTA + 0.30, 0.30 if panel == 0 else 0.98,
                t["por_ciento"].format(en_texto(100 * cola, t["coma"], decimales)),
                fontproperties=letra(22, True), color=ROJO, va="center")
        if panel == 0:
            ax.text(ANALISTA, 0.85, t["analista"], fontproperties=letra(12, True), color=TITULO, ha="center", va="bottom")
        marcas = np.arange(-1.5, 2.01, 0.5)
        ax.set_xticks(marcas, [en_texto(v, t["coma"], 1) if panel == 1 else "" for v in marcas])
        ax.set_yticks([])
        ejes_limpios(ax)
        ax.tick_params(length=4, color=GRIS)
        ax.spines["bottom"].set_color(GRIS)
    ax.set_xlabel(t["x"], fontproperties=letra(12), color=TITULO, labelpad=6)
    fig.savefig(AQUI / t["fichero"], dpi=200, facecolor="white")
    return fig


if __name__ == "__main__":
    for idioma in ("es", "en"):
        plt.close(dibujar_campanas(idioma))
        plt.close(dibujar_tabla(idioma))
        plt.close(dibujar_colas(idioma))
