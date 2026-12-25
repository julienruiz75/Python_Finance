# 365 notebooks : de zéro à quant trader

Un notebook Jupyter par jour pendant 365 jours. Chaque notebook est **un cours complet sur une seule notion** de finance de marché et de finance quantitative, du niveau débutant jusqu'au niveau quant trader : intuition, théorie et dérivations pas à pas, implémentation Python vérifiée, visualisations, application sur données réelles, puis **questions d'entretien quant trading avec leurs réponses détaillées**.

Tout est rédigé en français ; les termes techniques usuels (delta, smile, market making…) restent en anglais.

![Aperçu](docs/apercu.png)

## Avancement

`█░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` **14 / 365** jours (3.8%)

## Les cinq niveaux

| Niveau | Jours | Contenu |
|---|---|---|
| Bases | 1–59 | Marchés, instruments, rendements, probabilités, statistiques, séries temporelles |
| Intermédiaire | 60–120 | Taux et fixed income, calcul stochastique, Black-Scholes, méthodes numériques |
| Avancé | 121–212 | Greeks et hedging, volatilité (SVI, Dupire, Heston, SABR), exotiques et produits structurés |
| Expert | 213–304 | Portefeuille et risque, stratégies systématiques et backtesting, microstructure et market making |
| Quant trader | 305–365 | Machine learning pour le trading, quant trading avancé (vol arb, dispersion, delta one, cross-asset) |

Le plan complet, jour par jour, est dans [`plan_365_quant_trader.csv`](plan_365_quant_trader.csv).

## Notebooks publiés

| Jour | Notion | Niveau | Contenu |
|---|---|---|---|
| 001 | [Les outils du quant : Python, Jupyter, Git](notebooks/mois_01/jour_001_outils-quant-python-jupyter-git.ipynb) | Bases | Environnement, notebooks, versionnage, style graphique |
| 002 | [Qu'est-ce qu'un marché financier ?](notebooks/mois_01/jour_002_marche-financier.ipynb) | Bases | Buy-side / sell-side, primaire / secondaire, OTC vs bourse, rôle d'un trader |
| 003 | [Les classes d'actifs](notebooks/mois_01/jour_003_classes-actifs.ipynb) | Bases | Actions, taux, FX, matières premières, crédit, crypto ; tailles de marché |
| 004 | [Récupérer et manipuler des prix](notebooks/mois_01/jour_004_recuperer-manipuler-prix.ipynb) | Bases | OHLCV, index temporel pandas, resampling, données manquantes |
| 005 | [Rendements simples vs log](notebooks/mois_01/jour_005_rendements-simples-vs-log.ipynb) | Bases | r = P_t/P_{t-1} − 1 ; ln(P_t/P_{t-1}) ; additivité temporelle |
| 006 | [Valeur temps de l'argent](notebooks/mois_01/jour_006_valeur-temps-argent.ipynb) | Bases | Capitalisation discrète/continue, (1+r)^n, e^{rT}, VAN, TRI |
| 007 | [Panorama des produits dérivés](notebooks/mois_01/jour_007_panorama-produits-derives.ipynb) | Bases | Forwards, futures, options, swaps : rôle, usages, tailles de marché |
| 008 | [Actions, dividendes et indices](notebooks/mois_01/jour_008_actions-dividendes-indices.ipynb) | Bases | Prix ajusté, splits, indice pondéré par capitalisation |
| 009 | [Le carnet d'ordres et les types d'ordres](notebooks/mois_01/jour_009_carnet-ordres-types-ordres.ipynb) | Bases | Bid/ask, ordre limite, marché, stop, priorité prix-temps |
| 010 | [Coûts de transaction](notebooks/mois_01/jour_010_couts-transaction.ipynb) | Bases | Demi-spread, slippage, commission, impact |
| 011 | [Volatilité historique](notebooks/mois_01/jour_011_volatilite-historique.ipynb) | Bases | Écart-type annualisé σ√252, fenêtres glissantes, EWMA |
| 012 | [Covariance et corrélation](notebooks/mois_01/jour_012_covariance-correlation.ipynb) | Bases | Matrice Σ, Pearson vs Spearman, corrélation glissante |
| 013 | [Vente à découvert, levier et marge](notebooks/mois_01/jour_013_vente-decouvert-levier-marge.ipynb) | Bases | P&L long/short, appel de marge, coût d'emprunt |
| 014 | [Ratio de Sharpe et mesures de base](notebooks/mois_01/jour_014_ratio-sharpe-mesures-base.ipynb) | Bases | Sharpe, rendement ajusté du risque, annualisation |

## Structure de chaque notebook

1. En-tête, objectifs et prérequis
2. Intuition, avec un exemple concret de marché
3. Théorie et maths : définitions, dérivations pas à pas, hypothèses et limites
4. Implémentation Python commentée et vérifiée
5. Visualisations (Matplotlib pour les figures statiques, Plotly pour l'interactif)
6. Application sur données réelles
7. À retenir
8. Questions d'entretien quant trading, avec réponses détaillées
9. Pour aller plus loin

## Organisation du dépôt

```
├── plan_365_quant_trader.csv   # le plan, une ligne par jour
├── src/quantlib/               # fonctions réutilisées d'un jour à l'autre
│   ├── style.py                # thème graphique commun
│   ├── data.py                 # téléchargement de prix (yfinance) avec cache
│   ├── carnet.py               # carnet d'ordres et moteur d'appariement (jour 9)
│   ├── couts.py                # modèle de coûts de transaction (jour 10)
│   ├── volatilite.py           # volatilité historique : fenêtre glissante, EWMA (jour 11)
│   ├── correlation.py          # covariance, corrélation, Spearman, Fisher (jour 12)
│   ├── levier.py               # vente à découvert, levier, compte sur marge (jour 13)
│   └── performance.py          # Sharpe, Sortino, drawdown, erreur type du Sharpe (jour 14)
├── notebooks/mois_XX/          # les notebooks, un dossier par mois
└── data/                       # cache local des données (non versionné)
```

## Lancer les notebooks

```bash
git clone https://github.com/julienruiz75/Python_Finance.git
cd Python_Finance
pip install -r requirements.txt
jupyter lab
```

Les graphiques Plotly sont interactifs dans Jupyter et VS Code ; GitHub affiche à la place une image fixe.
