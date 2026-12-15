"""Thème graphique commun aux 365 notebooks.

Un seul appel en tête de notebook :

    from quantlib.style import apply_style
    apply_style()

configure Matplotlib et Plotly avec le même thème clair (fond blanc), la même palette
et les mêmes polices, pour que tous les graphiques du projet se ressemblent.
"""

from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.io as pio

# --- Couleurs de fond et de texte -------------------------------------------
FOND = "#FFFFFF"        # fond de la figure
PANNEAU = "#FFFFFF"     # fond de la zone de tracé
GRILLE = "#E6E9EF"      # lignes de grille discrètes
AXES = "#9AA3AF"        # traits des axes
TEXTE = "#1F2937"       # texte principal (gris très foncé, plus doux que le noir)
TEXTE_SECONDAIRE = "#6B7280"

# --- Palette fixe (6 couleurs), dans l'ordre d'utilisation -------------------
PALETTE = {
    "cyan": "#2F6DB5",      # bleu (couleur principale)
    "corail": "#D1495B",    # rouge
    "ambre": "#E3A21A",     # or
    "vert": "#2A9D8F",      # vert
    "violet": "#7B5EA7",    # violet
    "orange": "#EE7733",    # orange
}
COULEURS = list(PALETTE.values())

# Couleurs sémantiques utiles en finance
HAUSSE = PALETTE["vert"]
BAISSE = PALETTE["corail"]


def _style_matplotlib() -> None:
    """Applique le thème clair à Matplotlib."""
    mpl.rcParams.update({
        "figure.facecolor": FOND,
        "figure.edgecolor": FOND,
        "figure.figsize": (11, 5.5),
        "figure.dpi": 120,
        "savefig.facecolor": FOND,
        "savefig.bbox": "tight",
        "axes.facecolor": PANNEAU,
        "axes.edgecolor": AXES,
        "axes.labelcolor": TEXTE,
        "axes.titlecolor": TEXTE,
        "axes.titlesize": 15,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlepad": 12,
        "axes.labelsize": 12,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=COULEURS),
        "grid.color": GRILLE,
        "grid.linewidth": 0.8,
        "grid.alpha": 1.0,
        "xtick.color": AXES,
        "xtick.labelcolor": TEXTE_SECONDAIRE,
        "ytick.color": AXES,
        "ytick.labelcolor": TEXTE_SECONDAIRE,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "text.color": TEXTE,
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "legend.frameon": True,
        "legend.facecolor": FOND,
        "legend.framealpha": 0.9,
        "legend.edgecolor": GRILLE,
        "legend.labelcolor": TEXTE,
        "legend.fontsize": 11,
        "lines.linewidth": 2.0,
        "patch.edgecolor": FOND,
        "image.cmap": "viridis",
        "axes.formatter.use_locale": False,
    })


def _style_plotly(largeur_png: int = 1000, hauteur_png: int = 560) -> None:
    """Crée le template Plotly « quant » et le rend par défaut.

    Le rendu combine la sortie interactive (Jupyter, VS Code) et une image PNG
    de secours, affichée par GitHub qui n'exécute pas le JavaScript.
    """
    axe = dict(
        gridcolor=GRILLE, zerolinecolor=GRILLE, linecolor=AXES, showline=True,
        tickcolor=AXES, title_font=dict(color=TEXTE, size=13),
        tickfont=dict(color=TEXTE_SECONDAIRE, size=11),
    )
    template = go.layout.Template(
        layout=go.Layout(
            paper_bgcolor=FOND,
            plot_bgcolor=PANNEAU,
            font=dict(family="DejaVu Sans, Arial, sans-serif", color=TEXTE, size=13),
            title=dict(font=dict(size=18, color=TEXTE), x=0.02, xanchor="left"),
            colorway=COULEURS,
            separators=", ",   # convention française : virgule décimale, espace pour les milliers
            xaxis=axe,
            yaxis=axe,
            legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor=GRILLE,
                        font=dict(color=TEXTE)),
            hoverlabel=dict(bgcolor=FOND, bordercolor=AXES, font=dict(color=TEXTE)),
            margin=dict(l=70, r=30, t=80, b=60),
            scene=dict(
                xaxis=dict(backgroundcolor="#F5F7FA", gridcolor=GRILLE, color=TEXTE),
                yaxis=dict(backgroundcolor="#F5F7FA", gridcolor=GRILLE, color=TEXTE),
                zaxis=dict(backgroundcolor="#F5F7FA", gridcolor=GRILLE, color=TEXTE),
            ),
        )
    )
    pio.templates["quant"] = template
    pio.templates.default = "quant"
    pio.renderers.default = "plotly_mimetype+png"
    pio.renderers["png"].width = largeur_png
    pio.renderers["png"].height = hauteur_png
    pio.renderers["png"].scale = 1.4


def apply_style() -> None:
    """Applique le thème du projet à Matplotlib et à Plotly."""
    _style_matplotlib()
    _style_plotly()


def chandeliers(ax: plt.Axes, ohlc, largeur: float = 0.7, x=None) -> None:
    """Trace des chandeliers japonais avec Matplotlib.

    Parameters
    ----------
    ax : axes Matplotlib.
    ohlc : DataFrame avec les colonnes Open, High, Low, Close.
    largeur : largeur du corps, en fraction de l'écart entre deux barres.
    x : positions horizontales ; par défaut 0, 1, 2... (une barre par ligne,
        ce qui supprime visuellement les week-ends et jours fériés).
    """
    import numpy as np

    x = np.arange(len(ohlc)) if x is None else np.asarray(x)
    o, h, l, c = (ohlc[k].to_numpy() for k in ("Open", "High", "Low", "Close"))
    couleurs = np.where(c >= o, HAUSSE, BAISSE)
    ax.vlines(x, l, h, colors=couleurs, linewidth=1.0, zorder=2)
    bas = np.minimum(o, c)
    hauteur = np.maximum(np.abs(c - o), (h - l).max() * 1e-3)   # corps visible même si O = C
    ax.bar(x, hauteur, largeur, bottom=bas, color=couleurs, edgecolor=couleurs, linewidth=0.6, zorder=3)


def note(ax: plt.Axes, texte: str, x: float = 0.01, y: float = -0.16) -> None:
    """Ajoute une petite note de source sous un graphique Matplotlib."""
    ax.text(x, y, texte, transform=ax.transAxes, fontsize=9,
            color=TEXTE_SECONDAIRE, ha="left", va="top")
