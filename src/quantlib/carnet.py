"""Carnet d'ordres à cours limité avec priorité prix-temps (jour 9).

Un carnet d'ordres (*limit order book*) range les ordres limites en attente :
les ordres d'achat (côté *bid*) et les ordres de vente (côté *ask*). Un ordre
qui arrive est d'abord confronté au côté opposé : s'il croise, il est exécuté
contre les meilleurs prix, et à prix égal contre les ordres les plus anciens
(priorité prix-temps). Le reste éventuel d'un ordre limite est ajouté au carnet ;
le reste d'un ordre au marché est perdu (le carnet est vide de ce côté).

Exemple ::

    carnet = CarnetOrdres(tick=0.01)
    carnet.ajouter_limite("vente", 100.02, 300)
    carnet.ajouter_limite("achat", 99.98, 500)
    executions = carnet.ordre_marche("achat", 200)
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from itertools import count

import numpy as np
import pandas as pd


@dataclass
class Ordre:
    """Ordre limite en attente dans le carnet."""

    id: int
    sens: str          # "achat" ou "vente"
    prix: float
    quantite: int
    horodatage: int    # numéro d'arrivée : sert à la priorité temps


@dataclass
class Execution:
    """Transaction entre un ordre agressif et un ordre passif du carnet."""

    prix: float
    quantite: int
    id_passif: int     # identifiant de l'ordre limite servi
    sens_agresseur: str


@dataclass
class CarnetOrdres:
    """Carnet d'ordres à cours limité, priorité prix puis temps.

    Chaque côté est un dictionnaire ``prix -> file d'attente (deque) d'ordres``.
    Les prix sont arrondis au pas de cotation (``tick``) pour éviter les
    erreurs d'arrondi des flottants.
    """

    tick: float = 0.01
    bids: dict[float, deque[Ordre]] = field(default_factory=dict)
    asks: dict[float, deque[Ordre]] = field(default_factory=dict)
    _compteur: count = field(default_factory=count, repr=False)
    _ordres: dict[int, Ordre] = field(default_factory=dict, repr=False)

    # ------------------------------------------------------------------ outils
    def _arrondir(self, prix: float) -> float:
        """Ramène un prix sur la grille des ticks."""
        return round(round(prix / self.tick) * self.tick, 10)

    def _cote(self, sens: str) -> dict[float, deque[Ordre]]:
        """Côté du carnet où repose un ordre limite de ce sens."""
        return self.bids if sens == "achat" else self.asks

    @property
    def meilleur_bid(self) -> float | None:
        """Prix d'achat le plus élevé (None si le côté est vide)."""
        return max(self.bids) if self.bids else None

    @property
    def meilleur_ask(self) -> float | None:
        """Prix de vente le plus bas (None si le côté est vide)."""
        return min(self.asks) if self.asks else None

    @property
    def ids_ordres(self) -> list[int]:
        """Identifiants des ordres limites encore présents dans le carnet."""
        return list(self._ordres)

    def quantites_meilleures_limites(self) -> tuple[int, int]:
        """Quantités affichées au meilleur bid et au meilleur ask (0 si vide)."""
        q_bid = sum(o.quantite for o in self.bids[self.meilleur_bid]) if self.bids else 0
        q_ask = sum(o.quantite for o in self.asks[self.meilleur_ask]) if self.asks else 0
        return q_bid, q_ask

    @property
    def mid(self) -> float | None:
        """Milieu de fourchette (bid + ask) / 2."""
        if self.meilleur_bid is None or self.meilleur_ask is None:
            return None
        return (self.meilleur_bid + self.meilleur_ask) / 2

    @property
    def spread(self) -> float | None:
        """Fourchette ask - bid."""
        if self.meilleur_bid is None or self.meilleur_ask is None:
            return None
        return round(self.meilleur_ask - self.meilleur_bid, 10)

    # --------------------------------------------------------------- appariement
    def _apparier(self, sens: str, quantite: int, prix_limite: float | None) -> tuple[list[Execution], int]:
        """Exécute un ordre agressif contre le côté opposé.

        On sert d'abord le meilleur prix ; à prix égal, l'ordre le plus ancien
        (tête de la file). On s'arrête quand l'ordre est servi, quand le côté
        opposé est vide, ou quand le prix opposé dépasse la limite.
        Renvoie les exécutions et la quantité restante.
        """
        oppose = self.asks if sens == "achat" else self.bids
        executions: list[Execution] = []
        while quantite > 0 and oppose:
            meilleur = min(oppose) if sens == "achat" else max(oppose)
            if prix_limite is not None and (
                (sens == "achat" and meilleur > prix_limite) or (sens == "vente" and meilleur < prix_limite)
            ):
                break
            file = oppose[meilleur]
            while quantite > 0 and file:
                passif = file[0]
                q = min(quantite, passif.quantite)
                executions.append(Execution(meilleur, q, passif.id, sens))
                passif.quantite -= q
                quantite -= q
                if passif.quantite == 0:
                    file.popleft()
                    del self._ordres[passif.id]
            if not file:
                del oppose[meilleur]
        return executions, quantite

    # --------------------------------------------------------------- interface
    def ajouter_limite(self, sens: str, prix: float, quantite: int) -> tuple[int | None, list[Execution]]:
        """Envoie un ordre limite.

        La partie qui croise le côté opposé est exécutée immédiatement ; le
        reste est placé en fin de file à son prix. Renvoie l'identifiant de
        l'ordre resté dans le carnet (None s'il a été entièrement servi) et
        la liste des exécutions.
        """
        prix = self._arrondir(prix)
        executions, reste = self._apparier(sens, quantite, prix)
        if reste == 0:
            return None, executions
        numero = next(self._compteur)   # identifiant et rang d'arrivée
        ordre = Ordre(numero, sens, prix, reste, numero)
        self._cote(sens).setdefault(prix, deque()).append(ordre)
        self._ordres[ordre.id] = ordre
        return ordre.id, executions

    def ordre_marche(self, sens: str, quantite: int) -> list[Execution]:
        """Envoie un ordre au marché : exécuté à n'importe quel prix disponible."""
        executions, _ = self._apparier(sens, quantite, None)
        return executions

    def annuler(self, id_ordre: int) -> bool:
        """Retire un ordre limite du carnet. Renvoie False s'il n'existe plus."""
        ordre = self._ordres.pop(id_ordre, None)
        if ordre is None:
            return False
        cote = self._cote(ordre.sens)
        cote[ordre.prix].remove(ordre)
        if not cote[ordre.prix]:
            del cote[ordre.prix]
        return True

    def profondeur(self, niveaux: int = 10) -> pd.DataFrame:
        """Quantité totale par niveau de prix, des meilleurs prix vers l'extérieur.

        Colonnes : sens, prix, quantite, nb_ordres, quantite_cumulee.
        """
        lignes = []
        for sens, cote, inverse in (("achat", self.bids, True), ("vente", self.asks, False)):
            cumul = 0
            for prix in sorted(cote, reverse=inverse)[:niveaux]:
                q = sum(o.quantite for o in cote[prix])
                cumul += q
                lignes.append((sens, prix, q, len(cote[prix]), cumul))
        return pd.DataFrame(lignes, columns=["sens", "prix", "quantite", "nb_ordres", "quantite_cumulee"])


def prix_moyen_execution(executions: list[Execution]) -> float:
    """Prix moyen pondéré par les quantités (VWAP) d'une liste d'exécutions."""
    quantites = np.array([e.quantite for e in executions], dtype=float)
    prix = np.array([e.prix for e in executions])
    return float(np.sum(prix * quantites) / np.sum(quantites))


def carnet_realiste(
    mid: float = 50.0,
    tick: float = 0.01,
    spread_ticks: int = 2,
    niveaux: int = 20,
    taille_base: int = 400,
    seed: int = 9,
) -> CarnetOrdres:
    """Construit un carnet d'ordres plausible pour une action liquide.

    La quantité affichée croît avec la distance au mid (les ordres patients se
    placent plus loin), avec un bruit log-normal ; chaque niveau contient
    plusieurs ordres de tailles différentes, arrivés dans un ordre aléatoire.
    """
    rng = np.random.default_rng(seed)
    carnet = CarnetOrdres(tick=tick)
    meilleur_bid = round(mid - spread_ticks / 2 * tick, 10)
    meilleur_ask = round(mid + spread_ticks / 2 * tick, 10)
    demandes = []
    for k in range(niveaux):
        cible = taille_base * (1 + k) ** 0.6
        for sens, prix in (("achat", meilleur_bid - k * tick), ("vente", meilleur_ask + k * tick)):
            total = cible * rng.lognormal(0, 0.35)
            n_ordres = int(rng.integers(1, 6))
            tailles = np.maximum(10, np.round(rng.dirichlet(np.ones(n_ordres)) * total / 10) * 10).astype(int)
            demandes += [(sens, prix, int(t)) for t in tailles]
    for i in rng.permutation(len(demandes)):
        carnet.ajouter_limite(*demandes[i])
    return carnet
