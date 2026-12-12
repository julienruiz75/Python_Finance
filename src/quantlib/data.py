"""Chargement de données de marché avec cache local.

Les prix sont téléchargés avec yfinance puis enregistrés dans ``data/`` :
un notebook ré-exécuté relit le cache au lieu de retélécharger, ce qui le rend
reproductible même si Yahoo Finance modifie ou retire des données.
Si le téléchargement échoue, on peut basculer sur des prix simulés
(:func:`simuler_prix`) en le signalant dans le texte du notebook.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parents[2]
DOSSIER_DATA = RACINE / "data"


def _chemin_cache(nom: str) -> Path:
    DOSSIER_DATA.mkdir(exist_ok=True)
    return DOSSIER_DATA / f"{nom}.pkl"


def telecharger_ohlcv(
    tickers: str | list[str],
    debut: str,
    fin: str,
    intervalle: str = "1d",
    ajuste: bool = False,
) -> pd.DataFrame:
    """Télécharge des données OHLCV avec yfinance et les met en cache.

    Parameters
    ----------
    tickers : str ou liste de str
        Symbole(s) Yahoo Finance, par exemple ``"SPY"`` ou ``["SPY", "TLT"]``.
    debut, fin : str
        Dates au format ``"AAAA-MM-JJ"`` (la date de fin est exclue).
    intervalle : str
        Fréquence des barres (``"1d"``, ``"1wk"``, ``"1h"``...).
    ajuste : bool
        Si ``True``, les prix sont ajustés des dividendes et des splits.

    Returns
    -------
    pd.DataFrame
        Colonnes ``(champ, ticker)`` en MultiIndex : Open, High, Low, Close,
        Adj Close (si ``ajuste=False``) et Volume.
    """
    liste = [tickers] if isinstance(tickers, str) else list(tickers)
    nom = f"{'_'.join(t.replace('^', 'idx').replace('=', '') for t in liste)}_{debut}_{fin}_{intervalle}_{int(ajuste)}"
    chemin = _chemin_cache(nom)
    if chemin.exists():
        return pd.read_pickle(chemin)

    import yfinance as yf

    df = yf.download(liste, start=debut, end=fin, interval=intervalle,
                     auto_adjust=ajuste, progress=False, group_by="column")
    if df is None or df.empty:
        raise RuntimeError(f"Aucune donnée reçue pour {liste}")
    if not isinstance(df.columns, pd.MultiIndex):
        df.columns = pd.MultiIndex.from_product([df.columns, liste])
    df.index = pd.to_datetime(df.index).tz_localize(None)
    df.to_pickle(chemin)
    return df


def prix_cloture(
    tickers: str | list[str], debut: str, fin: str, ajuste: bool = True
) -> pd.DataFrame:
    """Renvoie un DataFrame de prix de clôture (une colonne par ticker)."""
    df = telecharger_ohlcv(tickers, debut, fin, ajuste=ajuste)
    return df["Close"].dropna(how="all")


def simuler_prix(
    n_jours: int = 1260,
    s0: float = 100.0,
    mu: float = 0.07,
    sigma: float = 0.20,
    seed: int = 42,
    debut: str = "2020-01-01",
) -> pd.Series:
    """Simule une trajectoire de prix journaliers réaliste (marche aléatoire log-normale).

    Les rendements log journaliers sont tirés d'une loi normale de moyenne
    ``(mu - sigma**2 / 2) / 252`` et d'écart-type ``sigma / sqrt(252)``.
    Le modèle est étudié en détail au jour 95 ; ici il sert de solution de repli.
    """
    rng = np.random.default_rng(seed)
    dt = 1 / 252
    rendements = rng.normal((mu - 0.5 * sigma**2) * dt, sigma * np.sqrt(dt), n_jours)
    dates = pd.bdate_range(debut, periods=n_jours)
    return pd.Series(s0 * np.exp(np.cumsum(rendements)), index=dates, name="Prix simulé")
