"""Estimateurs de volatilité historique (jour 11).

Conventions : rendements logarithmiques quotidiens, volatilité annualisée par
sqrt(jours_par_an) (252 pour les actions, 365 pour les cryptos qui cotent tous les jours).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def rendements_log(prix: pd.Series) -> pd.Series:
    """Rendements logarithmiques ln(P_t / P_{t-1}), sans la première valeur manquante."""
    return np.log(prix).diff().dropna()


def vol_glissante(rendements: pd.Series, fenetre: int, jours_par_an: int = 252,
                  moyenne_nulle: bool = True) -> pd.Series:
    """Volatilité historique annualisée sur une fenêtre glissante de ``fenetre`` jours.

    Avec ``moyenne_nulle=True`` : sigma_t = sqrt(jours_par_an / n * somme des r^2),
    sinon écart-type empirique (diviseur n - 1) autour de la moyenne de la fenêtre.
    """
    if moyenne_nulle:
        variance = (rendements ** 2).rolling(fenetre).mean()
    else:
        variance = rendements.rolling(fenetre).var(ddof=1)
    return np.sqrt(variance * jours_par_an)


def vol_ewma(rendements: pd.Series, lam: float = 0.94, jours_par_an: int = 252,
             fenetre_init: int = 21) -> pd.Series:
    """Volatilité EWMA (RiskMetrics) annualisée.

    sigma2_t = lam * sigma2_{t-1} + (1 - lam) * r_t^2, initialisée par la variance
    (moyenne nulle) des ``fenetre_init`` premiers rendements. La valeur à la date t
    utilise les rendements jusqu'à t inclus : c'est la prévision pour le jour t + 1.
    """
    r2 = (rendements ** 2).to_numpy()
    variance = np.empty_like(r2)
    variance[0] = r2[:fenetre_init].mean()
    for t in range(1, len(r2)):
        variance[t] = lam * variance[t - 1] + (1 - lam) * r2[t]
    return pd.Series(np.sqrt(variance * jours_par_an), index=rendements.index)


def demi_vie(lam: float) -> float:
    """Nombre de jours au bout duquel le poids d'une observation EWMA est divisé par deux."""
    return float(np.log(0.5) / np.log(lam))


def erreur_relative_theorique(fenetre: int) -> float:
    """Écart-type relatif de l'estimateur de volatilité, rendements normaux i.i.d. : 1 / sqrt(2n)."""
    return float(1 / np.sqrt(2 * fenetre))
