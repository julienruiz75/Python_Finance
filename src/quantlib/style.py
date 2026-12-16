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
PANNEAU = "#F5F7FA"     # fond de la zone de tracé : gris bleuté très clair
GRILLE = "#FFFFFF"      # grille blanche sur le panneau clair (lisible sans être chargée)
AXES = "#C3CAD4"        # traits des axes et des repères (ligne du zéro...)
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
        "figure.constrained_layout.use": True,     # mise en page automatique sans chevauchement
        "figure.constrained_layout.h_pad": 0.08,
        "figure.constrained_layout.w_pad": 0.08,
        "savefig.facecolor": FOND,
        "savefig.bbox": "tight",
        "axes.facecolor": PANNEAU,
        "axes.edgecolor": PANNEAU,
        "axes.labelcolor": TEXTE,
        "axes.titlecolor": TEXTE,
        "axes.titlesize": 15,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlepad": 14,
        "axes.labelsize": 12,
        "axes.labelpad": 8,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.prop_cycle": mpl.cycler(color=COULEURS),
        "axes.xmargin": 0.02,
        "grid.color": GRILLE,
        "grid.linewidth": 1.3,
        "grid.alpha": 1.0,
        "xtick.color": AXES,
        "xtick.labelcolor": TEXTE_SECONDAIRE,
        "ytick.color": AXES,
        "ytick.labelcolor": TEXTE_SECONDAIRE,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.minor.size": 0,
        "ytick.minor.size": 0,
        "xtick.major.pad": 6,
        "ytick.major.pad": 6,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "text.color": TEXTE,
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "legend.frameon": False,
        "legend.labelcolor": TEXTE,
        "legend.fontsize": 11,
        "legend.handlelength": 1.8,
        "legend.columnspacing": 1.6,
        "lines.linewidth": 2.2,
        "lines.solid_capstyle": "round",
        "patch.edgecolor": FOND,
        "image.cmap": "viridis",
        "axes.formatter.use_locale": False,
        # Dates au format français
        "date.autoformatter.year": "%Y",
        "date.autoformatter.month": "%m/%Y",
        "date.autoformatter.day": "%d/%m",
        "date.autoformatter.hour": "%Hh%M",
        "date.autoformatter.minute": "%Hh%M",
    })


def _style_plotly(largeur_png: int = 1000, hauteur_png: int = 560) -> None:
    """Crée le template Plotly « quant » et le rend par défaut.

    Le rendu combine la sortie interactive (Jupyter, VS Code) et une image PNG
    de secours, affichée par GitHub qui n'exécute pas le JavaScript.
    La légende est placée hors de la zone de tracé, entre le titre et le graphique.
    """
    axe = dict(
        gridcolor=GRILLE, gridwidth=1.3, zerolinecolor=AXES, zerolinewidth=1.2, showline=False,
        ticks="", title_font=dict(color=TEXTE, size=13), tickfont=dict(color=TEXTE_SECONDAIRE, size=12),
        title_standoff=10,
    )
    template = go.layout.Template(
        layout=go.Layout(
            paper_bgcolor=FOND,
            plot_bgcolor=PANNEAU,
            font=dict(family="DejaVu Sans, Arial, sans-serif", color=TEXTE, size=13),
            title=dict(font=dict(size=17, color=TEXTE, weight="bold"), x=0.01, xanchor="left",
                       y=0.975, yanchor="top", yref="container"),
            colorway=COULEURS,
            separators=", ",   # convention française : virgule décimale, espace pour les milliers
            xaxis=axe,
            yaxis=axe,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0,
                        bgcolor="rgba(0,0,0,0)", font=dict(color=TEXTE, size=12)),
            hoverlabel=dict(bgcolor=FOND, bordercolor=AXES, font=dict(color=TEXTE)),
            margin=dict(l=70, r=30, t=105, b=60),
            bargap=0.18,
            scene=dict(
                xaxis=dict(backgroundcolor=PANNEAU, gridcolor="#DDE2E9", color=TEXTE),
                yaxis=dict(backgroundcolor=PANNEAU, gridcolor="#DDE2E9", color=TEXTE),
                zaxis=dict(backgroundcolor=PANNEAU, gridcolor="#DDE2E9", color=TEXTE),
            ),
        ),
        data=dict(bar=[go.Bar(marker=dict(line=dict(width=0)))]),
    )
    pio.templates["quant"] = template
    pio.templates.default = "quant"
    pio.renderers.default = "plotly_mimetype+png"
    pio.renderers["png"].width = largeur_png
    pio.renderers["png"].height = hauteur_png
    pio.renderers["png"].scale = 1.4


_SET_TITLE_ORIGINAL = mpl.axes.Axes.set_title


def _set_title_avec_legende(self, label, *args, pad=None, **kwargs):
    """set_title qui réserve la place d'une légende placée au-dessus du graphique."""
    if pad is None and getattr(self, "_pad_legende", None) is not None:
        pad = self._pad_legende
    return _SET_TITLE_ORIGINAL(self, label, *args, pad=pad, **kwargs)


def apply_style() -> None:
    """Applique le thème du projet à Matplotlib et à Plotly."""
    _style_matplotlib()
    _style_plotly()
    mpl.axes.Axes.set_title = _set_title_avec_legende


def legende(ax: plt.Axes, *args, position: str = "dessus", ncol: int | None = None, **kwargs):
    """Place la légende d'un graphique Matplotlib hors de la zone de tracé.

    position = "dessus" : sur une ou plusieurs lignes, entre le titre et le graphique ;
    position = "droite" : en colonne, à droite du graphique (pour les longues légendes).
    Les arguments positionnels (poignées, libellés) sont transmis à ``ax.legend``.
    """
    kwargs.pop("loc", None)
    kwargs.pop("bbox_to_anchor", None)
    if args:
        poignees, libelles = args[0], list(args[1])
    else:
        poignees, libelles = ax.get_legend_handles_labels()
    if not libelles:
        return None
    if position == "droite":
        return ax.legend(poignees, libelles, loc="upper left", bbox_to_anchor=(1.01, 1.0), borderaxespad=0,
                         ncol=ncol or 1, **kwargs)
    ncol = ncol or min(len(libelles), 4 if max(len(t) for t in libelles) < 28 else 2)
    lignes = -(-len(libelles) // ncol)
    leg = ax.legend(poignees, libelles, loc="lower left", bbox_to_anchor=(0, 1.0), borderaxespad=0.3,
                    ncol=ncol, **kwargs)
    ax._pad_legende = 14 + 19 * lignes          # le titre (présent ou futur) remonte d'autant
    titre = ax.get_title(loc="left")
    if titre:
        ax.set_title(titre, loc="left")
    return leg


def degrade(ax: plt.Axes, x, y, couleur: str, base: float | None = None, alpha_max: float = 0.35,
            zorder: float = 1) -> None:
    """Remplit l'aire entre une courbe et une ligne de base avec un dégradé vertical.

    L'opacité vaut ``alpha_max`` au niveau de la courbe et s'estompe vers la base.
    """
    import numpy as np
    from matplotlib.colors import to_rgb
    from matplotlib.patches import Polygon

    x = mpl.dates.date2num(x) if np.issubdtype(np.asarray(x).dtype, np.datetime64) else np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    base = np.nanmin(y) if base is None else base
    haut = max(np.nanmax(y), base)
    bas = min(np.nanmin(y), base)
    image = np.zeros((256, 1, 4))
    image[:, :, :3] = to_rgb(couleur)
    distance = np.abs(np.linspace(haut, bas, 256) - base)     # 0 au niveau de la base
    image[:, 0, 3] = alpha_max * distance / max(distance.max(), 1e-12)
    rendu = ax.imshow(image, aspect="auto", extent=[x.min(), x.max(), bas, haut], origin="upper",
                      zorder=zorder, interpolation="bicubic")
    contour = Polygon(np.column_stack([np.r_[x[0], x, x[-1]], np.r_[base, y, base]]), closed=True,
                      facecolor="none", edgecolor="none")
    ax.add_patch(contour)
    rendu.set_clip_path(contour)
    rendu.sticky_edges.x[:] = []      # garder les marges automatiques autour des courbes
    rendu.sticky_edges.y[:] = []
    ax.set_autoscale_on(True)
    ax.autoscale_view()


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
