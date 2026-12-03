# Python_Finance — Finance de marché & Python, un notebook par jour

Projet personnel d'un stagiaire en salle de marché **equity derivatives**. Chaque jour, une notion de finance de marché est traitée dans un notebook complet, en français : théorie et maths, code Python commenté, graphiques, backtest quand c'est pertinent, et exercices corrigés.

## Installation

```bash
git clone https://github.com/julienruiz75/Python_Finance.git
cd Python_Finance
pip install -r requirements.txt
jupyter lab
```

## Programme (60 jours)

### Bloc 1 — Python pour la finance et données de marché (jours 1–10)

- [x] **Jour 1** — Anatomie des données de marché : OHLCV, Close vs Adj Close, rendements simples et log
- [ ] **Jour 2** — NumPy pour la finance : vectorisation, rendements, vol annualisée, simulations simples
- [ ] **Jour 3** — Pandas pour les séries temporelles : index de dates, resample, rolling, alignement multi-actifs
- [ ] **Jour 4** — Visualisation financière : chandeliers, performance base 100, drawdowns, heatmaps
- [ ] **Jour 5** — Statistiques des rendements : moments, queues épaisses, test de normalité, QQ-plot
- [ ] **Jour 6** — Corrélation et covariance : matrices, corrélations glissantes, décorrélation en crise
- [ ] **Jour 7** — Taux et actualisation : composition discrète/continue, valeur actuelle, courbe des taux
- [ ] **Jour 8** — Indicateurs de performance : Sharpe, Sortino, Calmar, max drawdown
- [ ] **Jour 9** — Écrire un moteur de backtest vectorisé propre (signaux, positions, coûts, biais)
- [ ] **Jour 10** — Projet de synthèse : tableau de bord d'analyse d'un actif

### Bloc 2 — Stratégies de trading et backtest (jours 11–20)

- [ ] **Jour 11** — Momentum time-series : croisement de moyennes mobiles
- [ ] **Jour 12** — Momentum cross-sectional : classement d'un univers d'actions
- [ ] **Jour 13** — Mean reversion : z-score, bandes de Bollinger, RSI
- [ ] **Jour 14** — Pairs trading : cointégration (Engle-Granger) et spread
- [ ] **Jour 15** — Volatility targeting et dimensionnement des positions
- [ ] **Jour 16** — Biais de backtest : look-ahead, survivorship, overfitting, data snooping
- [ ] **Jour 17** — Walk-forward et validation out-of-sample
- [ ] **Jour 18** — Coûts de transaction, slippage et turnover
- [ ] **Jour 19** — Saisonnalités et anomalies (effet jour de la semaine, fin de mois, overnight vs intraday)
- [ ] **Jour 20** — Projet de synthèse : comparer plusieurs stratégies sur un même univers

### Bloc 3 — Quant : portefeuille, facteurs, simulation (jours 21–30)

- [ ] **Jour 21** — Théorie de Markowitz : frontière efficiente
- [ ] **Jour 22** — Optimisation sous contraintes avec scipy (min variance, max Sharpe)
- [ ] **Jour 23** — CAPM : bêta, alpha, régression sur le marché
- [ ] **Jour 24** — Modèles factoriels : Fama-French et régression multi-facteurs
- [ ] **Jour 25** — Risk parity et contributions au risque
- [ ] **Jour 26** — Mouvement brownien géométrique : simulation de trajectoires
- [ ] **Jour 27** — Méthode de Monte Carlo : convergence, réduction de variance
- [ ] **Jour 28** — Volatilité : historique, EWMA, introduction au GARCH(1,1)
- [ ] **Jour 29** — Régimes de marché et clustering de volatilité
- [ ] **Jour 30** — Projet de synthèse : portefeuille multi-actifs rebalancé et backtesté

### Bloc 4 — Options et pricing (jours 31–42)

- [ ] **Jour 31** — Les options : calls, puts, payoffs, vocabulaire du desk
- [ ] **Jour 32** — Parité call-put et bornes d'arbitrage
- [ ] **Jour 33** — Modèle binomial (Cox-Ross-Rubinstein) : européennes et américaines
- [ ] **Jour 34** — Black-Scholes-Merton : dérivation et formule fermée
- [ ] **Jour 35** — Pricing d'options par Monte Carlo et comparaison à Black-Scholes
- [ ] **Jour 36** — Volatilité implicite : inversion par Newton-Raphson et Brent
- [ ] **Jour 37** — Smile et skew de volatilité sur des chaînes d'options réelles
- [ ] **Jour 38** — Surface de volatilité : interpolation et paramétrisation SVI
- [ ] **Jour 39** — Dividendes, taux et forward : pricing d'options sur actions
- [ ] **Jour 40** — Options exotiques : digitales, barrières, asiatiques
- [ ] **Jour 41** — Produits structurés equity : reverse convertible, autocall (pricing Monte Carlo)
- [ ] **Jour 42** — Projet de synthèse : pricer d'options multi-méthodes

### Bloc 5 — Greeks et hedging (jours 43–52)

- [ ] **Jour 43** — Delta : définition, dérivation, profils selon le spot et la maturité
- [ ] **Jour 44** — Gamma et convexité
- [ ] **Jour 45** — Vega et sensibilité à la volatilité
- [ ] **Jour 46** — Theta, rho et décomposition du P&L (theta vs gamma)
- [ ] **Jour 47** — Greeks d'ordre supérieur : vanna, volga, charm
- [ ] **Jour 48** — Delta hedging discret : simulation et erreur de couverture
- [ ] **Jour 49** — Hedging delta-gamma et delta-vega
- [ ] **Jour 50** — P&L d'un book d'options : attribution par greek
- [ ] **Jour 51** — Volatilité réalisée vs implicite : variance risk premium
- [ ] **Jour 52** — Projet de synthèse : gestion d'un book d'options sur un mois simulé

### Bloc 6 — Risque et stratégies d'options (jours 53–60)

- [ ] **Jour 53** — VaR historique, paramétrique et Monte Carlo
- [ ] **Jour 54** — Expected Shortfall et backtesting de VaR (test de Kupiec)
- [ ] **Jour 55** — Stress tests et scénarios sur un portefeuille d'options
- [ ] **Jour 56** — Stratégies d'options : spreads, straddles, strangles, butterflies
- [ ] **Jour 57** — Backtest de covered call et de put protectif
- [ ] **Jour 58** — Vente de volatilité : backtest d'une stratégie de straddle short
- [ ] **Jour 59** — Dispersion et corrélation implicite (introduction)
- [ ] **Jour 60** — Projet final : stratégie d'options backtestée avec gestion du risque et hedging
