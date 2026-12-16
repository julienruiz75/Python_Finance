"""Modèle de coûts de transaction d'un ordre (jour 10).

Toutes les fonctions renvoient un coût **par action**, exprimé en points de base
(1 bp = 0,01 %) du prix de référence, c'est-à-dire du mid au moment de la décision.
Le coût total se décompose en quatre briques :

- commission : frais du courtier (part fixe par ordre + part proportionnelle) ;
- demi-spread : prix payé pour traverser la fourchette ;
- slippage (glissement) : consommation de plusieurs limites du carnet par chaque ordre envoyé ;
- impact : déplacement du mid provoqué par l'ordre lui-même (loi empirique en racine carrée),
  payé en moyenne aux 2/3 de sa valeur au pic.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

BP = 1e4  # 1 = 10 000 points de base


@dataclass(frozen=True)
class Marche:
    """Caractéristiques de liquidité d'un titre.

    Attributes
    ----------
    prix : mid de référence (en devise).
    tick : pas de cotation (en devise).
    spread_ticks : fourchette moyenne, en nombre de ticks.
    profondeur : quantité moyenne affichée par niveau de prix (en actions).
    volume_jour : volume quotidien moyen, ADV (en actions).
    vol_jour : volatilité quotidienne des rendements (0,016 pour 1,6 %).
    y_impact : préfacteur Y de la loi en racine carrée (de l'ordre de 1).
    """

    prix: float = 50.0
    tick: float = 0.01
    spread_ticks: float = 2.0
    profondeur: float = 1_300.0
    volume_jour: float = 4_000_000.0
    vol_jour: float = 0.016
    y_impact: float = 1.0


@dataclass(frozen=True)
class Tarif:
    """Tarif du courtier : part fixe par ordre (en devise) et part proportionnelle (en bp)."""

    fixe: float = 5.0
    proportionnel_bp: float = 2.0


def commission_bp(quantite, marche: Marche, tarif: Tarif):
    """Commission par action en bp : fixe / notionnel + part proportionnelle."""
    notionnel = np.asarray(quantite, dtype=float) * marche.prix
    return tarif.fixe / notionnel * BP + tarif.proportionnel_bp


def demi_spread_bp(quantite, marche: Marche):
    """Demi-fourchette en bp, payée sur chaque action achetée au marché."""
    return np.full_like(np.asarray(quantite, dtype=float), marche.spread_ticks * marche.tick / 2 / marche.prix * BP)


def nombre_enfants(quantite, marche: Marche, n_max: int = 20):
    """Découpage de l'ordre : des enfants pas plus gros qu'une limite, au plus ``n_max`` dans la journée."""
    q = np.asarray(quantite, dtype=float)
    return np.clip(np.ceil(q / marche.profondeur), 1, n_max)


def slippage_bp(quantite, marche: Marche, n_max: int = 20):
    """Glissement moyen en bp quand chaque enfant traverse un carnet régulier.

    Un enfant de taille x, face à ``profondeur`` actions par tick, paie en moyenne
    (tick / 2) * (x / profondeur - 1) au-delà de la meilleure limite (formule du jour 9).
    """
    taille_enfant = np.asarray(quantite, dtype=float) / nombre_enfants(quantite, marche, n_max)
    surcout = marche.tick / 2 * np.maximum(taille_enfant / marche.profondeur - 1, 0)
    return surcout / marche.prix * BP


def impact_pic_bp(quantite, marche: Marche):
    """Impact au pic en bp (loi en racine carrée) : Y * sigma_jour * sqrt(Q / ADV).

    C'est le déplacement du mid entre le premier et le dernier enfant de l'ordre.
    """
    participation = np.asarray(quantite, dtype=float) / marche.volume_jour
    return marche.y_impact * marche.vol_jour * np.sqrt(participation) * BP


def impact_bp(quantite, marche: Marche):
    """Impact moyen payé en bp : 2/3 de l'impact au pic.

    Si l'impact croît comme la racine de la quantité déjà exécutée, à vitesse constante,
    la moyenne de sqrt(t) sur [0, 1] vaut 2/3 : chaque action paie en moyenne 2/3 du pic.
    """
    return 2 / 3 * impact_pic_bp(quantite, marche)


def decomposition_bp(quantite, marche: Marche, tarif: Tarif, n_max: int = 20) -> dict[str, np.ndarray]:
    """Les quatre composantes du coût par action (en bp) et leur total."""
    briques = {
        "commission": commission_bp(quantite, marche, tarif),
        "demi-spread": demi_spread_bp(quantite, marche),
        "slippage": slippage_bp(quantite, marche, n_max),
        "impact": impact_bp(quantite, marche),
    }
    briques["total"] = sum(briques.values())
    return briques
