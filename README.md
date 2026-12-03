# Python_Finance — Finance de marché & Python, un notebook par jour

Projet personnel d'un stagiaire en salle de marché **equity derivatives**. Chaque jour, une notion de finance de marché est traitée dans un notebook complet, en français : théorie et maths, code Python commenté, graphiques, backtest quand c'est pertinent, et exercices corrigés.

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
| 🟢 Débutant | 1–25 | Fondations Python · Maths et statistiques financières |
| 🔵 Intermédiaire | 26–50 | Backtest et stratégies · Portefeuille et facteurs |
| 🟠 Avancé | 51–75 | Pricing d'options · Greeks et hedging |
| 🔴 Expert | 76–100 | Gestion des risques · Modèles avancés et quant |

---

## 🟢 Niveau 1 — Débutant

### Bloc 1 — Fondations Python pour la finance (jours 1–12)

- [x] **Jour 1** — Anatomie des données de marché : OHLCV, Close vs Adj Close, rendements simples et log
- [ ] **Jour 2** — Python essentiel : types, listes, dictionnaires, fonctions — calculateur de P&L et d'intérêts composés
- [ ] **Jour 3** — Boucles et conditions : échéancier d'un prêt, flux d'une obligation, ordres stop
- [ ] **Jour 4** — Programmation orientée objet : classes `Action`, `Obligation`, `Option`, `Portefeuille`
- [ ] **Jour 5** — NumPy : vectorisation, broadcasting, rendements et volatilité sur matrices de prix
- [ ] **Jour 6** — NumPy aléatoire : graines, lois usuelles, premières simulations de prix
- [ ] **Jour 7** — Pandas I : DataFrame, index temporel, sélection, nettoyage des données
- [ ] **Jour 8** — Pandas II : resample, rolling, groupby, alignement et fusion multi-actifs
- [ ] **Jour 9** — Visualisation financière : chandeliers, base 100, drawdowns, heatmaps (matplotlib et plotly)
- [ ] **Jour 10** — Sources de données : yfinance, FRED, CSV, calendriers de trading, valeurs manquantes
- [ ] **Jour 11** — Code propre : fonctions réutilisables, module `utils`, tests avec `assert` et `pytest`
- [ ] **Jour 12** — 🧩 Projet : tableau de bord d'analyse d'une action

### Bloc 2 — Maths et statistiques financières (jours 13–25)

- [ ] **Jour 13** — Statistiques des rendements : moyenne, variance, skewness, kurtosis, annualisation
- [ ] **Jour 14** — Distributions : normalité, queues épaisses, loi de Student, QQ-plot, Jarque-Bera
- [ ] **Jour 15** — Corrélation et covariance : matrices, corrélations glissantes, décorrélation en crise
- [ ] **Jour 16** — Régression linéaire : moindres carrés, bêta d'une action, statsmodels
- [ ] **Jour 17** — Séries temporelles : stationnarité, test ADF, autocorrélation, marche aléatoire
- [ ] **Jour 18** — Taux et actualisation : composition discrète et continue, VAN, TRI
- [ ] **Jour 19** — Obligations : prix, rendement actuariel, duration, convexité
- [ ] **Jour 20** — Courbe des taux : bootstrap, interpolation, modèle de Nelson-Siegel
- [ ] **Jour 21** — Indicateurs de performance : Sharpe, Sortino, Calmar, Information ratio, max drawdown
- [ ] **Jour 22** — De la marche aléatoire au mouvement brownien
- [ ] **Jour 23** — Mouvement brownien géométrique et lemme d'Itô
- [ ] **Jour 24** — Méthode de Monte Carlo : convergence, intervalles de confiance, réduction de variance
- [ ] **Jour 25** — 🧩 Projet : rapport statistique complet sur un univers d'actions

---

## 🔵 Niveau 2 — Intermédiaire

### Bloc 3 — Backtest et stratégies de trading (jours 26–38)

- [ ] **Jour 26** — Construire un moteur de backtest vectorisé : signaux, positions, P&L
- [ ] **Jour 27** — Les biais de backtest : look-ahead, survivorship, data snooping
- [ ] **Jour 28** — Coûts de transaction, slippage et turnover
- [ ] **Jour 29** — Momentum time-series : croisement de moyennes mobiles
- [ ] **Jour 30** — Trend following multi-actifs : breakouts de Donchian
- [ ] **Jour 31** — Momentum cross-sectional : classement d'un univers d'actions
- [ ] **Jour 32** — Mean reversion : z-score, bandes de Bollinger, RSI
- [ ] **Jour 33** — Pairs trading : cointégration d'Engle-Granger et trading du spread
- [ ] **Jour 34** — Filtre de Kalman : ratio de couverture dynamique en pairs trading
- [ ] **Jour 35** — Saisonnalités : jour de la semaine, fin de mois, overnight vs intraday
- [ ] **Jour 36** — Dimensionnement des positions : volatility targeting et critère de Kelly
- [ ] **Jour 37** — Walk-forward, optimisation des paramètres et deflated Sharpe ratio
- [ ] **Jour 38** — 🧩 Projet : comparer plusieurs stratégies sur un même univers

### Bloc 4 — Portefeuille et facteurs (jours 39–50)

- [ ] **Jour 39** — Théorie de Markowitz : frontière efficiente
- [ ] **Jour 40** — Optimisation sous contraintes avec scipy : variance minimale, Sharpe maximal
- [ ] **Jour 41** — CAPM : bêta, alpha, security market line
- [ ] **Jour 42** — Modèle de Fama-French : régression multi-facteurs
- [ ] **Jour 43** — Construire ses facteurs : value, momentum, low volatility, quality
- [ ] **Jour 44** — Risk parity et contributions au risque
- [ ] **Jour 45** — Modèle de Black-Litterman
- [ ] **Jour 46** — Estimer la covariance : shrinkage de Ledoit-Wolf, analyse en composantes principales
- [ ] **Jour 47** — Rebalancement : calendaire vs par seuils, impact des coûts
- [ ] **Jour 48** — Estimateurs de volatilité : historique, EWMA, Parkinson, Garman-Klass
- [ ] **Jour 49** — Modèles GARCH : estimation et prévision de la volatilité
- [ ] **Jour 50** — 🧩 Projet : allocation multi-actifs rebalancée et backtestée

---

## 🟠 Niveau 3 — Avancé

### Bloc 5 — Pricing d'options (jours 51–63)

- [ ] **Jour 51** — Les options : calls, puts, payoffs, vocabulaire du desk
- [ ] **Jour 52** — Forwards et futures : cost of carry, dividendes, repo
- [ ] **Jour 53** — Parité call-put et bornes d'arbitrage
- [ ] **Jour 54** — Modèle binomial de Cox-Ross-Rubinstein
- [ ] **Jour 55** — Black-Scholes-Merton I : portefeuille de couverture et EDP
- [ ] **Jour 56** — Black-Scholes-Merton II : formule fermée, propriétés, limites
- [ ] **Jour 57** — Pricing par Monte Carlo et comparaison à Black-Scholes
- [ ] **Jour 58** — Différences finies : résolution numérique de l'EDP (explicite, implicite, Crank-Nicolson)
- [ ] **Jour 59** — Options américaines : arbre binomial et Longstaff-Schwartz
- [ ] **Jour 60** — Volatilité implicite : Newton-Raphson et méthode de Brent
- [ ] **Jour 61** — Smile et skew de volatilité sur des chaînes d'options réelles
- [ ] **Jour 62** — Surface de volatilité : interpolation et paramétrisation SVI
- [ ] **Jour 63** — 🧩 Projet : pricer d'options multi-méthodes

### Bloc 6 — Greeks et hedging (jours 64–75)

- [ ] **Jour 64** — Delta : dérivation, profils selon le spot et la maturité
- [ ] **Jour 65** — Gamma et convexité
- [ ] **Jour 66** — Vega et sensibilité à la volatilité
- [ ] **Jour 67** — Theta, rho et arbitrage theta-gamma du P&L
- [ ] **Jour 68** — Greeks de second ordre : vanna, volga, charm
- [ ] **Jour 69** — Greeks numériques : différences finies, pathwise, likelihood ratio
- [ ] **Jour 70** — Delta hedging discret : simulation et erreur de couverture
- [ ] **Jour 71** — Hedging delta-gamma et delta-vega
- [ ] **Jour 72** — Attribution du P&L d'un book d'options par greek
- [ ] **Jour 73** — Volatilité réalisée vs implicite : variance risk premium
- [ ] **Jour 74** — Stratégies d'options : spreads, straddles, strangles, butterflies, condors
- [ ] **Jour 75** — 🧩 Projet : gérer un book d'options sur un mois simulé

---

## 🔴 Niveau 4 — Expert

### Bloc 7 — Gestion des risques (jours 76–85)

- [ ] **Jour 76** — Value at Risk : historique, paramétrique, Monte Carlo
- [ ] **Jour 77** — Expected Shortfall et backtesting de VaR (Kupiec, Christoffersen)
- [ ] **Jour 78** — Théorie des valeurs extrêmes : POT et loi de Pareto généralisée
- [ ] **Jour 79** — Copules : modéliser la dépendance entre actifs
- [ ] **Jour 80** — Stress tests et scénarios historiques sur un book d'options
- [ ] **Jour 81** — Risque de liquidité et impact de marché : modèle d'Almgren-Chriss
- [ ] **Jour 82** — Risque de contrepartie : exposition future et introduction à la CVA
- [ ] **Jour 83** — Cadre réglementaire : sensibilités FRTB et SIMM
- [ ] **Jour 84** — Construire un tableau de bord de risque
- [ ] **Jour 85** — 🧩 Projet : système de risque d'un portefeuille actions et options

### Bloc 8 — Modèles avancés et quant expert (jours 86–100)

- [ ] **Jour 86** — Volatilité locale : formule de Dupire
- [ ] **Jour 87** — Modèle de Heston : simulation et pricing par transformée de Fourier
- [ ] **Jour 88** — Calibration de Heston sur une surface réelle
- [ ] **Jour 89** — Modèles à sauts : diffusion de Merton
- [ ] **Jour 90** — Modèle SABR
- [ ] **Jour 91** — Options exotiques : barrières, asiatiques, lookbacks, digitales
- [ ] **Jour 92** — Produits structurés equity : reverse convertible et autocall
- [ ] **Jour 93** — Variance swaps et indice VIX
- [ ] **Jour 94** — Dispersion et corrélation implicite
- [ ] **Jour 95** — Microstructure : carnet d'ordres, spread, market making d'Avellaneda-Stoikov
- [ ] **Jour 96** — Machine learning I : features, labels, validation croisée purgée
- [ ] **Jour 97** — Machine learning II : gradient boosting pour prédire les rendements, et ses pièges
- [ ] **Jour 98** — Backtest de stratégies de volatilité : covered call, put protectif, short straddle
- [ ] **Jour 99** — Performance du code : vectorisation avancée et Numba pour le pricing
- [ ] **Jour 100** — 🏁 Projet final : mini-desk quant (pricing, hedging, risque et stratégie)
