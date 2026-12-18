"""Covariance et corrélation (jour 12).

Conventions : rendements logarithmiques quotidiens, une colonne par actif ;
les covariances sont annualisées en multipliant par ``jours_par_an`` (252 pour les actions).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def matrice_covariance(rendements: pd.DataFrame, jours_par_an: int = 252,
                       moyenne_nulle: bool = False) -> pd.DataFrame:
    """Matrice de covariance annualisée Sigma des rendements (une colonne par actif).

    Avec ``moyenne_nulle=False`` : estimateur sans biais, diviseur n - 1, autour des moyennes.
    Avec ``moyenne_nulle=True`` : Sigma_ij = jours_par_an / n * somme des r_i * r_j,
    la convention RiskMetrics déjà utilisée pour la volatilité au jour 11.
    Les lignes contenant une valeur manquante sont retirées pour que Sigma reste cohérente.
    """
    r = rendements.dropna()
    if moyenne_nulle:
        x = r.to_numpy()
        sigma = x.T @ x / len(x)
    else:
        sigma = np.cov(r.to_numpy(), rowvar=False, ddof=1)
    return pd.DataFrame(sigma * jours_par_an, index=r.columns, columns=r.columns)


def covariance_vers_correlation(sigma: pd.DataFrame) -> pd.DataFrame:
    """Passe de la covariance Sigma à la corrélation C = D^-1 Sigma D^-1, avec D = diag(sigma_i)."""
    vols = np.sqrt(np.diag(sigma))
    correlation = sigma.to_numpy() / np.outer(vols, vols)
    np.fill_diagonal(correlation, 1.0)
    return pd.DataFrame(correlation, index=sigma.index, columns=sigma.columns)


def correlation_vers_covariance(correlation: pd.DataFrame | np.ndarray, vols) -> np.ndarray:
    """Reconstruit Sigma = D C D à partir des corrélations et des volatilités."""
    vols = np.asarray(vols, dtype=float)
    return np.outer(vols, vols) * np.asarray(correlation, dtype=float)


def correlation_spearman(x, y) -> float:
    """Corrélation de Spearman : corrélation de Pearson entre les rangs de x et de y.

    Les ex aequo reçoivent leur rang moyen, comme dans ``scipy.stats.spearmanr``.
    """
    donnees = pd.DataFrame({"x": np.asarray(x, dtype=float), "y": np.asarray(y, dtype=float)}).dropna()
    rangs = donnees.rank(method="average")
    return float(np.corrcoef(rangs["x"], rangs["y"])[0, 1])


def correlation_glissante(x: pd.Series, y: pd.Series, fenetre: int) -> pd.Series:
    """Corrélation de Pearson sur une fenêtre glissante de ``fenetre`` observations communes."""
    donnees = pd.concat([x, y], axis=1, join="inner").dropna()
    return donnees.iloc[:, 0].rolling(fenetre).corr(donnees.iloc[:, 1])


def intervalle_fisher(rho: float, n: int, niveau: float = 0.95) -> tuple[float, float]:
    """Intervalle de confiance d'une corrélation de Pearson par la transformation de Fisher.

    z = atanh(rho) est approximativement normale d'écart-type 1 / sqrt(n - 3)
    (observations normales i.i.d.) ; on construit l'intervalle sur z puis on revient par tanh.
    """
    from scipy.stats import norm

    quantile = norm.ppf(0.5 + niveau / 2)
    z = np.arctanh(rho)
    demi_largeur = quantile / np.sqrt(n - 3)
    return float(np.tanh(z - demi_largeur)), float(np.tanh(z + demi_largeur))


def volatilite_portefeuille(poids, sigma) -> float:
    """Volatilité d'un portefeuille de poids w : sqrt(w' Sigma w)."""
    w = np.asarray(poids, dtype=float)
    return float(np.sqrt(w @ np.asarray(sigma, dtype=float) @ w))


def correlation_moyenne(correlation: pd.DataFrame | np.ndarray) -> float:
    """Moyenne des corrélations deux à deux (hors diagonale)."""
    c = np.asarray(correlation, dtype=float)
    n = c.shape[0]
    return float((c.sum() - np.trace(c)) / (n * (n - 1)))
