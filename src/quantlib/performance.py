"""Mesures de performance de base : rendement annualisé, Sharpe, Sortino, drawdown (jour 14).

Conventions : rendements simples périodiques (quotidiens par défaut), 252 périodes par an,
taux sans risque exprimé en taux annuel (scalaire ou série alignée sur les rendements)
et converti en taux périodique par division par ``periodes_par_an``.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import norm


def rendements_excedentaires(rendements: pd.Series | pd.DataFrame, taux_sans_risque=0.0,
                             periodes_par_an: int = 252):
    """Rendements diminués du taux sans risque de la période (taux annuel / periodes_par_an)."""
    rf = taux_sans_risque
    if isinstance(rf, pd.Series):
        rf = rf.reindex(rendements.index).ffill()
        if isinstance(rendements, pd.DataFrame):
            return rendements.sub(rf / periodes_par_an, axis=0)
    return rendements - rf / periodes_par_an


def rendement_annualise(rendements: pd.Series | pd.DataFrame, periodes_par_an: int = 252):
    """Rendement annualisé géométrique (CAGR) : (prod(1 + r))^(periodes_par_an / n) - 1."""
    n = rendements.count()
    return (1 + rendements).prod() ** (periodes_par_an / n) - 1


def ratio_sharpe(rendements: pd.Series | pd.DataFrame, taux_sans_risque=0.0,
                 periodes_par_an: int = 252):
    """Ratio de Sharpe annualisé : moyenne des rendements excédentaires / écart-type, fois sqrt(periodes_par_an)."""
    exces = rendements_excedentaires(rendements, taux_sans_risque, periodes_par_an)
    return exces.mean() / exces.std(ddof=1) * np.sqrt(periodes_par_an)


def erreur_type_sharpe(sharpe_periodique: float, n: int, asymetrie: float = 0.0,
                       kurtosis: float = 3.0) -> float:
    """Erreur type d'un Sharpe estimé sur n périodes (non annualisé), formule de Lo (2002) / Mertens (2002).

    Avec des rendements normaux (asymétrie 0, kurtosis 3) : sqrt((1 + SR²/2) / n).
    Le résultat s'annualise en le multipliant par sqrt(periodes_par_an), comme le Sharpe.
    """
    sr = sharpe_periodique
    return np.sqrt((1 - asymetrie * sr + (kurtosis - 1) / 4 * sr**2) / n)


def sharpe_glissant(rendements: pd.Series, fenetre: int, taux_sans_risque=0.0,
                    periodes_par_an: int = 252) -> pd.Series:
    """Ratio de Sharpe annualisé sur une fenêtre glissante de ``fenetre`` périodes."""
    exces = rendements_excedentaires(rendements, taux_sans_risque, periodes_par_an)
    roulant = exces.rolling(fenetre)
    return roulant.mean() / roulant.std() * np.sqrt(periodes_par_an)


def ratio_sortino(rendements: pd.Series | pd.DataFrame, taux_sans_risque=0.0,
                  periodes_par_an: int = 252):
    """Ratio de Sortino annualisé : rendement excédentaire moyen / écart-type des seules pertes (semi-écart)."""
    exces = rendements_excedentaires(rendements, taux_sans_risque, periodes_par_an)
    semi_ecart = np.sqrt((np.minimum(exces, 0) ** 2).mean())
    return exces.mean() / semi_ecart * np.sqrt(periodes_par_an)


def drawdown(rendements: pd.Series) -> pd.Series:
    """Perte depuis le plus haut historique de la valeur cumulée (nombre négatif ou nul)."""
    valeur = (1 + rendements).cumprod()
    return valeur / valeur.cummax() - 1


def drawdown_max(rendements: pd.Series | pd.DataFrame):
    """Plus forte perte depuis un plus haut (nombre négatif)."""
    if isinstance(rendements, pd.DataFrame):
        return rendements.apply(drawdown_max)
    return drawdown(rendements.dropna()).min()


def probabilite_perte(sharpe_annuel: float, annees: float) -> float:
    """P(rendement excédentaire cumulé < 0 sur ``annees``) si les rendements sont i.i.d. normaux : N(-SR·sqrt(T))."""
    return norm.cdf(-sharpe_annuel * np.sqrt(annees))


def sharpe_combine(sharpe_1: float, sharpe_2: float, correlation: float) -> float:
    """Sharpe maximal d'une combinaison optimale de deux stratégies (poids libres, levier libre)."""
    s1, s2, rho = sharpe_1, sharpe_2, correlation
    return np.sqrt((s1**2 + s2**2 - 2 * rho * s1 * s2) / (1 - rho**2))
