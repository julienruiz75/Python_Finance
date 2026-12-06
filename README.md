# Python_Finance — Finance de marché & Python, un notebook par jour

Projet personnel d'un stagiaire en salle de marché **equity derivatives**. Chaque jour, une notion de finance de marché est traitée dans un notebook complet, en français : théorie et maths, code Python commenté, graphiques, backtest quand c'est pertinent, et une conclusion.

## Installation

```bash
git clone https://github.com/julienruiz75/Python_Finance.git
cd Python_Finance
pip install -r requirements.txt
jupyter lab
```

## Programme (100 jours)

| Niveau | Jours | Blocs |
|---|---|---|
| 🟢 Débutant | 1–22 | Les librairies essentielles appliquées à la finance · Fondamentaux quant |
| 🔵 Intermédiaire | 23–48 | Backtest et stratégies de trading · Portefeuille et facteurs |
| 🟠 Avancé | 49–70 | Gestion des risques · Pricing d'options |
| 🔴 Expert | 71–100 | Greeks, hedging et stratégies d'options · Modèles avancés et stratégies quant |

---

## 🟢 Niveau 1 — Débutant

### Bloc 1 — Les librairies essentielles appliquées à la finance (jours 1–12)

- [x] **Jour 1** — [Les librairies Python de la finance](001_librairies_python_finance.ipynb) : ce que fait chaque librairie, appliqué à 9 classes d'actifs (action, indice, ETF, change, crypto, or, pétrole, taux, VIX)
- [x] **Jour 2** — [Python express pour la finance](002_python_express_finance.ipynb) : types, fonctions, classes — un mini-portefeuille en objets
- [x] **Jour 3** — [NumPy I](003_numpy_vectorisation_covariance.ipynb) : vectorisation, broadcasting, rendements, volatilité et matrice de covariance
- [ ] **Jour 4** — NumPy II : nombres aléatoires, lois usuelles, simulation de trajectoires de prix
- [ ] **Jour 5** — Pandas I : anatomie des données de marché (OHLCV, Close vs Adj Close, dividendes), index de dates, nettoyage, rendements simples et log
- [ ] **Jour 6** — Pandas II : multi-actifs, resample, rolling, groupby, fusion
- [ ] **Jour 7** — Matplotlib et Seaborn : performance base 100, drawdowns, distributions, heatmaps de corrélation
- [ ] **Jour 8** — Plotly : chandeliers, graphiques interactifs, premier mini-dashboard
- [ ] **Jour 9** — SciPy : lois statistiques, tests, optimisation (`minimize`) et recherche de racines (`brentq`)
- [ ] **Jour 10** — Statsmodels : régression et bêta, test de stationnarité ADF, autocorrélations
- [ ] **Jour 11** — scikit-learn : régression, ACP sur des rendements, clustering de régimes de marché
- [ ] **Jour 12** — 🧩 Projet : tableau de bord d'analyse d'une action et boîte à outils `utils.py` réutilisable

### Bloc 2 — Fondamentaux quant (jours 13–22)

- [ ] **Jour 13** — Statistiques des rendements : moments, queues épaisses, Jarque-Bera, QQ-plot
- [ ] **Jour 14** — Corrélation, covariance et diversification
- [ ] **Jour 15** — Indicateurs de performance : Sharpe, Sortino, Calmar, Information ratio
- [ ] **Jour 16** — Drawdowns : profondeur, durée, temps de récupération
- [ ] **Jour 17** — Taux et actualisation : composition continue, VAN, obligations, duration, convexité
- [ ] **Jour 18** — Mouvement brownien géométrique et lemme d'Itô
- [ ] **Jour 19** — Méthode de Monte Carlo : convergence, intervalles de confiance, réduction de variance
- [ ] **Jour 20** — Estimateurs de volatilité : historique, EWMA, Parkinson, Garman-Klass
- [ ] **Jour 21** — Premier pas en risque : VaR et Expected Shortfall
- [ ] **Jour 22** — 🧩 Projet : rapport quantitatif complet sur un univers d'actions

---

## 🔵 Niveau 2 — Intermédiaire

### Bloc 3 — Backtest et stratégies de trading (jours 23–37)

- [ ] **Jour 23** — Construire un moteur de backtest vectorisé : signaux, positions, P&L
- [ ] **Jour 24** — Les biais de backtest : look-ahead, survivorship, data snooping
- [ ] **Jour 25** — Coûts de transaction, slippage et turnover
- [ ] **Jour 26** — Momentum time-series : croisement de moyennes mobiles
- [ ] **Jour 27** — Trend following multi-actifs : breakouts de Donchian
- [ ] **Jour 28** — Momentum cross-sectional : classement d'un univers d'actions
- [ ] **Jour 29** — Mean reversion : z-score, bandes de Bollinger, RSI
- [ ] **Jour 30** — Pairs trading : cointégration d'Engle-Granger et trading du spread
- [ ] **Jour 31** — Filtre de Kalman : ratio de couverture dynamique
- [ ] **Jour 32** — Saisonnalités : jour de la semaine, fin de mois, overnight vs intraday
- [ ] **Jour 33** — Dimensionnement des positions : volatility targeting et critère de Kelly
- [ ] **Jour 34** — Walk-forward, optimisation des paramètres et deflated Sharpe ratio
- [ ] **Jour 35** — Backtest événementiel orienté objet : ordres, exécution, portefeuille
- [ ] **Jour 36** — Tear sheet : rapport de performance professionnel d'une stratégie
- [ ] **Jour 37** — 🧩 Projet : comparer plusieurs stratégies sur un même univers

### Bloc 4 — Portefeuille et facteurs (jours 38–48)

- [ ] **Jour 38** — Théorie de Markowitz : frontière efficiente
- [ ] **Jour 39** — Optimisation sous contraintes : variance minimale, Sharpe maximal
- [ ] **Jour 40** — CAPM : bêta, alpha, security market line
- [ ] **Jour 41** — Modèle de Fama-French : régression multi-facteurs
- [ ] **Jour 42** — Construire ses facteurs : value, momentum, low volatility, quality
- [ ] **Jour 43** — Risk parity et contributions au risque
- [ ] **Jour 44** — Modèle de Black-Litterman
- [ ] **Jour 45** — Estimer la covariance : shrinkage de Ledoit-Wolf et ACP
- [ ] **Jour 46** — Rebalancement : calendaire vs par seuils, impact des coûts
- [ ] **Jour 47** — Modèles GARCH : estimation et prévision de la volatilité
- [ ] **Jour 48** — 🧩 Projet : allocation multi-actifs rebalancée et backtestée

---

## 🟠 Niveau 3 — Avancé

### Bloc 5 — Gestion des risques (jours 49–58)

- [ ] **Jour 49** — Value at Risk : historique, paramétrique, Monte Carlo
- [ ] **Jour 50** — Expected Shortfall et backtesting de VaR (Kupiec, Christoffersen)
- [ ] **Jour 51** — Décomposition du risque : VaR marginale, VaR par composante
- [ ] **Jour 52** — Théorie des valeurs extrêmes : POT et loi de Pareto généralisée
- [ ] **Jour 53** — Copules : modéliser la dépendance entre actifs
- [ ] **Jour 54** — Stress tests : scénarios historiques (2008, 2020) et hypothétiques
- [ ] **Jour 55** — Régimes de marché : modèles de Markov cachés
- [ ] **Jour 56** — Risque de liquidité et impact de marché : modèle d'Almgren-Chriss
- [ ] **Jour 57** — Construire un tableau de bord de risque
- [ ] **Jour 58** — 🧩 Projet : système de risque d'un portefeuille actions

### Bloc 6 — Pricing d'options (jours 59–70)

- [ ] **Jour 59** — Les options : calls, puts, payoffs, vocabulaire du desk
- [ ] **Jour 60** — Forwards et futures : cost of carry, dividendes, repo
- [ ] **Jour 61** — Parité call-put et bornes d'arbitrage
- [ ] **Jour 62** — Modèle binomial de Cox-Ross-Rubinstein
- [ ] **Jour 63** — Black-Scholes-Merton I : portefeuille de couverture et EDP
- [ ] **Jour 64** — Black-Scholes-Merton II : formule fermée, propriétés, limites
- [ ] **Jour 65** — Pricing par Monte Carlo et comparaison à Black-Scholes
- [ ] **Jour 66** — Différences finies : explicite, implicite, Crank-Nicolson
- [ ] **Jour 67** — Options américaines : arbre binomial et Longstaff-Schwartz
- [ ] **Jour 68** — Volatilité implicite : Newton-Raphson et méthode de Brent
- [ ] **Jour 69** — Smile, skew et surface de volatilité : paramétrisation SVI
- [ ] **Jour 70** — 🧩 Projet : pricer d'options multi-méthodes

---

## 🔴 Niveau 4 — Expert

### Bloc 7 — Greeks, hedging et stratégies d'options (jours 71–85)

- [ ] **Jour 71** — Delta : dérivation, profils selon le spot et la maturité
- [ ] **Jour 72** — Gamma et convexité
- [ ] **Jour 73** — Vega et sensibilité à la volatilité
- [ ] **Jour 74** — Theta, rho et arbitrage theta-gamma du P&L
- [ ] **Jour 75** — Greeks de second ordre : vanna, volga, charm
- [ ] **Jour 76** — Greeks numériques : différences finies, pathwise, likelihood ratio
- [ ] **Jour 77** — Delta hedging discret : simulation et erreur de couverture
- [ ] **Jour 78** — Hedging delta-gamma et delta-vega
- [ ] **Jour 79** — Attribution du P&L d'un book d'options par greek
- [ ] **Jour 80** — Volatilité réalisée vs implicite : variance risk premium
- [ ] **Jour 81** — Stratégies d'options : spreads, straddles, strangles, butterflies, condors
- [ ] **Jour 82** — Backtest : covered call et put protectif
- [ ] **Jour 83** — Backtest : vente de volatilité (short straddle, short strangle)
- [ ] **Jour 84** — Risque d'un book d'options : VaR, stress tests sur spot et vol
- [ ] **Jour 85** — 🧩 Projet : gérer un book d'options sur un mois simulé

### Bloc 8 — Modèles avancés et stratégies quant (jours 86–100)

- [ ] **Jour 86** — Volatilité locale : formule de Dupire
- [ ] **Jour 87** — Modèle de Heston : simulation et pricing par transformée de Fourier
- [ ] **Jour 88** — Calibration de Heston sur une surface réelle
- [ ] **Jour 89** — Modèles à sauts : diffusion de Merton
- [ ] **Jour 90** — Modèle SABR
- [ ] **Jour 91** — Options exotiques : barrières, asiatiques, lookbacks, digitales
- [ ] **Jour 92** — Produits structurés equity : reverse convertible et autocall
- [ ] **Jour 93** — Variance swaps et indice VIX
- [ ] **Jour 94** — Dispersion et corrélation implicite
- [ ] **Jour 95** — Arbitrage statistique : eigen-portfolios par ACP
- [ ] **Jour 96** — Microstructure : carnet d'ordres et market making d'Avellaneda-Stoikov
- [ ] **Jour 97** — Machine learning I : features, labels, validation croisée purgée
- [ ] **Jour 98** — Machine learning II : gradient boosting pour prédire les rendements, et ses pièges
- [ ] **Jour 99** — Performance du code : vectorisation avancée et Numba pour le pricing
- [ ] **Jour 100** — 🏁 Projet final : mini-desk quant (stratégie, pricing, hedging et risque)
