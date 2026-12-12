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

## Programme (100 jours)

| Niveau | Jours | Blocs |
|---|---|---|
| 🟢 Débutant | 1–25 | Les marchés et les outils · Taux, change et futures · Fondamentaux quantitatifs |
| 🔵 Intermédiaire | 26–50 | Les options · Stratégies de trading et backtest |
| 🟠 Avancé | 51–80 | Portefeuille et facteurs · Greeks et couverture · Gestion des risques |
| 🔴 Expert | 81–100 | Pricing avancé et volatilité · Produits complexes et stratégies quant |

Chaque ligne indique la **notion de finance** du jour, puis, en italique, **ce qu'on apprend en Python** en la traitant.

---

## 🟢 Niveau 1 — Débutant

### Bloc 1 — Les marchés et les outils (jours 1–8)

- [x] **Jour 1** — [Les marchés financiers et leurs classes d'actifs](001_marches_financiers_classes_actifs.ipynb) : à quoi servent les marchés, qui y intervient, 8 classes d'actifs (action, indice, change, crypto, or, pétrole, taux, VIX), rendement, volatilité, drawdown · *premiers outils : yfinance, pandas, NumPy, Matplotlib*
- [x] **Jour 2** — [Ordres, positions et P&L](002_ordres_positions_pnl.ipynb) : ordre, notionnel, frais, prix de revient, P&L réalisé et latent, poids d'un portefeuille · *les bases de Python : types, listes, dictionnaires, boucles, fonctions, erreurs, classes*
- [x] **Jour 3** — [Risque et diversification d'un portefeuille](003_risque_diversification_portefeuille.ipynb) : covariance, corrélation, matrice de covariance, risque d'un portefeuille, limite de la diversification · *NumPy : tableaux, vectorisation, broadcasting, produit matriciel*
- [x] **Jour 4** — [Comment fonctionne un marché](004_carnet_ordres_liquidite.ipynb) : carnet d'ordres, bid/ask, spread, ordres au marché et à cours limité, teneurs de marché, liquidité · *classes, files de priorité, simulation d'un carnet d'ordres*
- [x] **Jour 5** — [Les actions](005_actions_dividendes_splits_valorisation.ipynb) : capitalisation, dividendes, splits, prix ajusté, rendement total, valorisation (PER) · *pandas I : OHLCV, index de dates, nettoyage*
- [x] **Jour 6** — [Les indices et les ETF](006_indices_etf_ponderation.ipynb) : pondération par capitalisation, par prix ou équipondérée, rebalancement, tracking error · *pandas II : `groupby`, `merge`, `resample`*
- [x] **Jour 7** — [Rendement et risque d'un actif](007_distribution_rendements_queues_epaisses.ipynb) : distributions, moments, queues épaisses, Jarque-Bera, QQ-plot · *`scipy.stats`, Seaborn*
- [ ] **Jour 8** — Mesurer une performance : Sharpe, Sortino, Calmar, information ratio, drawdowns (profondeur, durée, récupération) · *écrire son propre module `utils.py`*

### Bloc 2 — Taux, change et futures (jours 9–16)

- [ ] **Jour 9** — Le temps et l'argent : intérêts simples, composés et continus, actualisation, VAN, TRI · *`scipy.optimize.brentq` (recherche de racines)*
- [ ] **Jour 10** — Les obligations : coupon, prix, taux actuariel, prix pied de coupon et coupon couru · *dataclasses, calendriers de dates*
- [ ] **Jour 11** — Duration et convexité : mesurer et couvrir le risque de taux · *dérivées numériques, vectorisation*
- [ ] **Jour 12** — La courbe des taux : taux zéro-coupon, bootstrapping, interpolation, modèle de Nelson-Siegel · *`scipy.interpolate`, `scipy.optimize`*
- [ ] **Jour 13** — Le risque de crédit : spread de crédit, probabilité de défaut, taux de recouvrement, introduction aux CDS · *pandas, courbes de crédit*
- [ ] **Jour 14** — Le change (FX) : cotations, cross-rates, parité des taux couverte, forward de change, carry trade · *pandas multi-séries*
- [ ] **Jour 15** — Forwards et futures : appels de marge, cost of carry, base, contango et backwardation, roll · *Plotly : courbes de futures interactives*
- [ ] **Jour 16** — 🧩 Projet : tableau de bord multi-actifs (actions, taux, change, matières premières) · *Plotly : dashboard, réutilisation de `utils.py`*

### Bloc 3 — Fondamentaux quantitatifs (jours 17–25)

- [ ] **Jour 17** — Le CAPM : bêta, alpha, risque systématique et spécifique, security market line · *statsmodels : régression, tests statistiques*
- [ ] **Jour 18** — Le hasard des prix : marche aléatoire, mouvement brownien, mouvement brownien géométrique, loi log-normale · *`numpy.random`, simulation*
- [ ] **Jour 19** — Le lemme d'Itô expliqué simplement : pourquoi $-\sigma^2/2$, du calcul différentiel au calcul stochastique · *simulation et vérification numérique*
- [ ] **Jour 20** — La méthode de Monte Carlo : principe, convergence, intervalles de confiance, réduction de variance · *vectorisation avancée*
- [ ] **Jour 21** — Estimer la volatilité : historique, EWMA, Parkinson, Garman-Klass · *fenêtres glissantes, `ewm`*
- [ ] **Jour 22** — Séries temporelles : stationnarité, autocorrélation, test ADF, retour à la moyenne · *statsmodels : `adfuller`, `acf`*
- [ ] **Jour 23** — Premier pas en risque : Value at Risk et Expected Shortfall · *quantiles, `scipy.stats`*
- [ ] **Jour 24** — Les facteurs de marché : analyse en composantes principales des actions et des taux · *scikit-learn : `PCA`*
- [ ] **Jour 25** — 🧩 Projet : rapport quantitatif complet sur un univers d'actions

---

## 🔵 Niveau 2 — Intermédiaire

### Bloc 4 — Les options (jours 26–35)

- [ ] **Jour 26** — Les options : call, put, prime, strike, échéance, payoffs, moneyness, vocabulaire du desk · *Matplotlib : profils de payoff*
- [ ] **Jour 27** — Parité call-put et bornes d'arbitrage · *vérification sur données réelles*
- [ ] **Jour 28** — Lire une chaîne d'options réelle : prix, volumes, open interest, volatilité implicite affichée · *yfinance `option_chain`, pandas*
- [ ] **Jour 29** — Le modèle binomial de Cox-Ross-Rubinstein : réplication et probabilité risque-neutre · *arbres en NumPy*
- [ ] **Jour 30** — Black-Scholes I : hypothèses, portefeuille de couverture, équation aux dérivées partielles · *SymPy : calcul symbolique*
- [ ] **Jour 31** — Black-Scholes II : formule fermée, propriétés, limites du modèle · *`scipy.stats.norm`, fonctions vectorisées*
- [ ] **Jour 32** — La volatilité implicite : définition, Newton-Raphson et méthode de Brent · *`scipy.optimize`*
- [ ] **Jour 33** — Smile, skew et surface de volatilité sur des données réelles · *Plotly : surfaces 3D*
- [ ] **Jour 34** — Stratégies d'options : spreads, straddles, strangles, butterflies, condors · *classes : un constructeur de stratégies*
- [ ] **Jour 35** — 🧩 Projet : pricer d'options multi-méthodes (binomial, Black-Scholes, Monte Carlo)

### Bloc 5 — Stratégies de trading et backtest (jours 36–50)

- [ ] **Jour 36** — Construire un moteur de backtest vectorisé : signaux, positions, P&L · *pandas avancé*
- [ ] **Jour 37** — Les biais de backtest : look-ahead, survivorship, data snooping
- [ ] **Jour 38** — Coûts de transaction, slippage et turnover
- [ ] **Jour 39** — Momentum time-series : croisement de moyennes mobiles
- [ ] **Jour 40** — Trend following multi-actifs : breakouts de Donchian
- [ ] **Jour 41** — Momentum cross-sectional : classement d'un univers d'actions
- [ ] **Jour 42** — Mean reversion : z-score, bandes de Bollinger, RSI
- [ ] **Jour 43** — Pairs trading : cointégration d'Engle-Granger et trading du spread · *statsmodels : `coint`*
- [ ] **Jour 44** — Filtre de Kalman : ratio de couverture dynamique
- [ ] **Jour 45** — Saisonnalités : jour de la semaine, fin de mois, overnight vs intraday
- [ ] **Jour 46** — Dimensionnement des positions : volatility targeting et critère de Kelly
- [ ] **Jour 47** — Walk-forward, optimisation des paramètres et deflated Sharpe ratio
- [ ] **Jour 48** — Backtest événementiel orienté objet : ordres, exécution, portefeuille · *programmation objet avancée*
- [ ] **Jour 49** — Tear sheet : rapport de performance professionnel d'une stratégie
- [ ] **Jour 50** — 🧩 Projet : comparer plusieurs stratégies sur un même univers

---

## 🟠 Niveau 3 — Avancé

### Bloc 6 — Portefeuille et facteurs (jours 51–60)

- [ ] **Jour 51** — Théorie de Markowitz : frontière efficiente
- [ ] **Jour 52** — Optimisation sous contraintes : variance minimale, Sharpe maximal · *`scipy.optimize.minimize`, cvxpy*
- [ ] **Jour 53** — Modèle de Fama-French : régression multi-facteurs
- [ ] **Jour 54** — Construire ses facteurs : value, momentum, low volatility, quality
- [ ] **Jour 55** — Risk parity et budgets de risque
- [ ] **Jour 56** — Modèle de Black-Litterman
- [ ] **Jour 57** — Estimer la covariance : shrinkage de Ledoit-Wolf · *scikit-learn : `LedoitWolf`*
- [ ] **Jour 58** — Rebalancement : calendaire vs par seuils, impact des coûts
- [ ] **Jour 59** — Modèles GARCH : estimation et prévision de la volatilité · *`arch`*
- [ ] **Jour 60** — 🧩 Projet : allocation multi-actifs rebalancée et backtestée

### Bloc 7 — Greeks et couverture (jours 61–70)

- [ ] **Jour 61** — Delta : dérivation, profils selon le spot et la maturité
- [ ] **Jour 62** — Gamma et convexité
- [ ] **Jour 63** — Vega et sensibilité à la volatilité
- [ ] **Jour 64** — Theta, rho et arbitrage theta-gamma du P&L
- [ ] **Jour 65** — Greeks de second ordre : vanna, volga, charm
- [ ] **Jour 66** — Greeks numériques : différences finies, pathwise, likelihood ratio
- [ ] **Jour 67** — Delta hedging discret : simulation et erreur de couverture
- [ ] **Jour 68** — Couverture delta-gamma et delta-vega
- [ ] **Jour 69** — Attribution du P&L d'un book d'options par greek
- [ ] **Jour 70** — 🧩 Projet : gérer un book d'options sur un mois simulé

### Bloc 8 — Gestion des risques (jours 71–80)

- [ ] **Jour 71** — Value at Risk : historique, paramétrique, Monte Carlo
- [ ] **Jour 72** — Expected Shortfall et backtesting de VaR (Kupiec, Christoffersen)
- [ ] **Jour 73** — Décomposition du risque : VaR marginale, VaR par composante
- [ ] **Jour 74** — Théorie des valeurs extrêmes : POT et loi de Pareto généralisée
- [ ] **Jour 75** — Copules : modéliser la dépendance entre actifs
- [ ] **Jour 76** — Stress tests : scénarios historiques (2008, 2020, 2022) et hypothétiques
- [ ] **Jour 77** — Régimes de marché : modèles de Markov cachés · *`hmmlearn`*
- [ ] **Jour 78** — Risque de liquidité et impact de marché : modèle d'Almgren-Chriss
- [ ] **Jour 79** — Risque d'un book d'options : VaR, stress tests sur spot et volatilité
- [ ] **Jour 80** — 🧩 Projet : système de risque d'un portefeuille

---

## 🔴 Niveau 4 — Expert

### Bloc 9 — Pricing avancé et volatilité (jours 81–90)

- [ ] **Jour 81** — Différences finies : schémas explicite, implicite, Crank-Nicolson · *matrices creuses SciPy*
- [ ] **Jour 82** — Options américaines : arbre binomial et Longstaff-Schwartz
- [ ] **Jour 83** — Monte Carlo avancé : variables antithétiques, de contrôle, quasi-Monte Carlo · *Numba*
- [ ] **Jour 84** — Volatilité locale : formule de Dupire
- [ ] **Jour 85** — Modèle de Heston : simulation et pricing par transformée de Fourier
- [ ] **Jour 86** — Calibration de Heston sur une surface réelle
- [ ] **Jour 87** — Modèles à sauts : diffusion de Merton
- [ ] **Jour 88** — Modèle SABR
- [ ] **Jour 89** — Paramétrisation SVI et absence d'arbitrage sur la surface
- [ ] **Jour 90** — Variance swaps, indice VIX et prime de risque de variance

### Bloc 10 — Produits complexes et stratégies quant (jours 91–100)

- [ ] **Jour 91** — Options exotiques : barrières, asiatiques, lookbacks, digitales
- [ ] **Jour 92** — Produits structurés equity : reverse convertible et autocall
- [ ] **Jour 93** — Dispersion et corrélation implicite
- [ ] **Jour 94** — Backtest : covered call et put protectif
- [ ] **Jour 95** — Backtest : vente de volatilité (short straddle, short strangle)
- [ ] **Jour 96** — Arbitrage statistique : eigen-portfolios par ACP
- [ ] **Jour 97** — Microstructure : market making d'Avellaneda-Stoikov
- [ ] **Jour 98** — Machine learning I : features, labels, validation croisée purgée
- [ ] **Jour 99** — Machine learning II : gradient boosting pour prédire les rendements, et ses pièges
- [ ] **Jour 100** — 🏁 Projet final : mini-desk quant (stratégie, pricing, couverture et risque)
