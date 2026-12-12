# Python_Finance — Apprendre la finance de marché avec Python, un notebook par jour

Projet personnel d'un stagiaire en salle de marché **equity derivatives**.

**Le but :** apprendre la **finance de marché**, du niveau débutant au niveau expert, en utilisant Python. Chaque jour traite **une notion de finance** dans un notebook complet, en français. Python et ses librairies (NumPy, pandas, SciPy, statsmodels, scikit-learn…) s'apprennent **au fil des notions**, au moment où le problème financier en a besoin.

Chaque notebook contient :

- la notion expliquée **à partir de zéro**, avec **tous les termes de marché définis** ;
- les **maths détaillées** pas à pas (définitions, dérivations, exemples chiffrés) ;
- l'**outil Python du jour** expliqué, et du code **commenté ligne par ligne** ;
- des **graphiques** sur des données réelles ;
- un **backtest** quand la notion s'y prête ;
- une lecture « desk » (comment c'est utilisé en salle de marché) et une **conclusion**.

## Installation

```bash
git clone https://github.com/julienruiz75/Python_Finance.git
cd Python_Finance
pip install -r requirements.txt
jupyter lab
```

## Programme (365 jours)

Le programme complet, jour par jour, est dans **[PLAN.md](PLAN.md)** : une notion de finance par jour pendant un an, en 4 niveaux et 20 blocs.

| Niveau | Jours | Contenu |
|---|---|---|
| 🟢 Débutant | 1–67 | les marchés, les statistiques, les taux, le change et les futures |
| 🔵 Intermédiaire | 68–132 | les options, le backtest et la gestion de portefeuille |
| 🟠 Avancé | 133–226 | les greeks, la volatilité, le risque, les dérivés de taux, de change et de matières premières |
| 🔴 Expert | 227–365 | méthodes numériques, modèles de volatilité, exotiques, produits structurés, microstructure, quant, machine learning et projet final |

## Notebooks publiés

- [x] **Jour 1** — [Les marchés financiers et leurs classes d'actifs](001_marches_financiers_classes_actifs.ipynb) : à quoi servent les marchés, qui y intervient, 8 classes d'actifs (action, indice, change, crypto, or, pétrole, taux, VIX), rendement, volatilité, drawdown · *premiers outils : yfinance, pandas, NumPy, Matplotlib*
- [x] **Jour 2** — [Ordres, positions et P&L](002_ordres_positions_pnl.ipynb) : ordre, notionnel, frais, prix de revient, P&L réalisé et latent, poids d'un portefeuille · *les bases de Python : types, listes, dictionnaires, boucles, fonctions, erreurs, classes*
- [x] **Jour 3** — [Risque et diversification d'un portefeuille](003_risque_diversification_portefeuille.ipynb) : covariance, corrélation, matrice de covariance, risque d'un portefeuille, limite de la diversification · *NumPy : tableaux, vectorisation, broadcasting, produit matriciel*
- [x] **Jour 4** — [Comment fonctionne un marché](004_carnet_ordres_liquidite.ipynb) : carnet d'ordres, bid/ask, spread, ordres au marché et à cours limité, teneurs de marché, liquidité · *classes, files de priorité, simulation d'un carnet d'ordres*
- [x] **Jour 5** — [Les actions](005_actions_dividendes_splits_valorisation.ipynb) : capitalisation, dividendes, splits, prix ajusté, rendement total, valorisation (PER) · *pandas I : OHLCV, index de dates, nettoyage*
- [x] **Jour 6** — [Les indices et les ETF](006_indices_etf_ponderation.ipynb) : pondération par capitalisation, par prix ou équipondérée, rebalancement, tracking error · *pandas II : `groupby`, `merge`, `resample`*
- [x] **Jour 7** — [Rendement et risque d'un actif](007_distribution_rendements_queues_epaisses.ipynb) : distributions, moments, queues épaisses, Jarque-Bera, QQ-plot · *`scipy.stats`, Seaborn*

Prochain notebook : voir le premier jour non coché de [PLAN.md](PLAN.md).
