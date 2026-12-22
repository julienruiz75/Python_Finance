"""Vente à découvert, levier et compte sur marge (jour 13).

Conventions :
- marge = fonds propres / valeur de marché de la position (en fraction, 0,25 = 25 %) ;
- levier = valeur de marché de la position / fonds propres ;
- intérêts et frais d'emprunt courus chaque jour calendaire sur une base ACT/360,
  la convention des taux monétaires en dollars et en euros (jour 60).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def rendement_fonds_propres(rendement_actif, levier: float, taux_financement: float = 0.0,
                            duree: float = 1.0):
    """Rendement des fonds propres d'une position longue à levier fixé au départ.

    R_E = L * R_A - (L - 1) * r * T : on gagne L fois le rendement de l'actif
    et on paie les intérêts sur la part empruntée (L - 1) des fonds propres.
    """
    return levier * np.asarray(rendement_actif, dtype=float) - (levier - 1) * taux_financement * duree


def prix_appel_marge(prix_entree: float, marge_initiale: float, marge_maintenance: float,
                     sens: str = "long") -> float:
    """Prix de clôture qui déclenche l'appel de marge, intérêts et dividendes ignorés.

    Long  : P* = P0 (1 - m0) / (1 - mm)   (baisse du prix) ;
    short : P* = P0 (1 + m0) / (1 + mm)   (hausse du prix).
    """
    if sens == "long":
        return prix_entree * (1 - marge_initiale) / (1 - marge_maintenance)
    if sens == "short":
        return prix_entree * (1 + marge_initiale) / (1 + marge_maintenance)
    raise ValueError("sens doit valoir 'long' ou 'short'")


def simuler_compte_marge(
    prix: pd.Series,
    sens: str,
    capital: float,
    marge_initiale: float = 0.5,
    marge_maintenance: float = 0.25,
    taux_debiteur: float = 0.0,
    taux_crediteur: float = 0.0,
    frais_emprunt: float = 0.0,
    dividendes: pd.Series | None = None,
    reaction: str = "liquidation",
) -> pd.DataFrame:
    """Simule jour par jour un compte sur marge qui ouvre une position à la première date.

    Parameters
    ----------
    prix : prix de clôture, indexés par date.
    sens : "long" (achat financé en partie par un emprunt d'argent) ou
        "short" (vente de titres empruntés, le produit de la vente reste en garantie).
    capital : fonds propres déposés au départ ; la position vaut capital / marge_initiale.
    marge_initiale, marge_maintenance : en fraction de la valeur de marché.
    taux_debiteur : taux annuel payé sur l'argent emprunté (long).
    taux_crediteur : taux annuel reçu sur le cash en garantie (short, souvent nul pour un particulier).
    frais_emprunt : coût annuel d'emprunt des titres, en fraction de leur valeur (short).
    dividendes : montant par action à la date de détachement ; reçu par le long, payé par le short.
    reaction : que faire lors d'un appel de marge, vérifié à chaque clôture :
        "liquidation" : la position est soldée au prix de clôture, le compte s'arrête ;
        "depot" : l'investisseur dépose juste assez pour revenir à la marge de maintenance.

    Returns
    -------
    DataFrame indexé par date : prix, exposition, fonds_propres, marge, levier,
    appel (booléen), depot (montant déposé ce jour) et depots_cumules.
    """
    if sens not in ("long", "short") or reaction not in ("liquidation", "depot"):
        raise ValueError("sens : 'long' ou 'short' ; reaction : 'liquidation' ou 'depot'")
    signe = 1.0 if sens == "long" else -1.0
    quantite = capital / (marge_initiale * prix.iloc[0])
    dividendes = pd.Series(dtype=float) if dividendes is None else dividendes
    # Long : on doit "cash" (négatif) au courtier. Short : cash positif = produit de la vente + dépôt.
    cash = capital - signe * quantite * prix.iloc[0]
    depots_cumules, lignes, date_prec = 0.0, [], prix.index[0]

    for date, p in prix.items():
        dt = (date - date_prec).days / 360
        if cash < 0:
            cash *= 1 + taux_debiteur * dt                       # intérêts sur la dette
        else:
            cash *= 1 + taux_crediteur * dt                      # rémunération du cash en garantie
        if sens == "short":
            cash -= frais_emprunt * quantite * p * dt            # coût d'emprunt des titres
        cash += signe * quantite * dividendes.get(date, 0.0)     # dividende reçu (long) ou payé (short)

        exposition = quantite * p
        fonds_propres = cash + signe * exposition
        appel = fonds_propres / exposition < marge_maintenance
        depot = 0.0
        if appel and reaction == "depot":
            depot = marge_maintenance * exposition - fonds_propres
            cash += depot
            fonds_propres += depot
            depots_cumules += depot
        lignes.append({"date": date, "prix": p, "exposition": exposition, "fonds_propres": fonds_propres,
                       "marge": fonds_propres / exposition, "levier": exposition / fonds_propres,
                       "appel": appel, "depot": depot, "depots_cumules": depots_cumules})
        date_prec = date
        if appel and reaction == "liquidation":
            break                                                # position soldée à la clôture
    return pd.DataFrame(lignes).set_index("date")


def levier_apres_mouvement(variation, levier_initial: float, sens: str = "long"):
    """Levier d'une position non réajustée après une variation relative du prix (frais ignorés).

    Long  : L = (1 + x) / ((1 + x) - (1 - 1/L0)) ;
    short : L = (1 + x) / ((1 + 1/L0) - (1 + x)).
    Renvoie NaN quand les fonds propres sont négatifs ou nuls (compte ruiné).
    """
    x = np.asarray(variation, dtype=float)
    m0 = 1 / levier_initial
    if sens == "long":
        fonds_propres = (1 + x) - (1 - m0)
    else:
        fonds_propres = (1 + m0) - (1 + x)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(fonds_propres > 0, (1 + x) / fonds_propres, np.nan)


def jours_pour_couvrir(actions_vendues_a_decouvert: float, volume_quotidien_moyen: float) -> float:
    """Days to cover : nombre de jours de volume moyen nécessaires pour racheter tous les shorts."""
    return actions_vendues_a_decouvert / volume_quotidien_moyen
