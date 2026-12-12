# Programme — 365 jours de finance de marché avec Python

Un notebook par jour pendant un an, du niveau débutant au niveau expert. Chaque jour traite **une notion de finance** ; l'outil Python indiqué en italique s'apprend en traitant la notion.

Les jours cochés sont publiés : le lien mène au notebook. Retour au [README](README.md).

## Vue d'ensemble

| Niveau | Jours | Contenu |
|---|---|---|
| 🟢 Débutant | 1–67 | les marchés, les statistiques, les taux, le change et les futures |
| 🔵 Intermédiaire | 68–132 | les options, le backtest et la gestion de portefeuille |
| 🟠 Avancé | 133–226 | les greeks, la volatilité, le risque et les dérivés de taux, de change et de matières premières |
| 🔴 Expert | 227–365 | les méthodes numériques, les modèles de volatilité, les exotiques, les produits structurés, la microstructure, le quant et le projet final |

| Bloc | Jours | Nombre de jours |
|---|---|---|
| 🟢 1. [Les marchés et les outils](#bloc-1--les-marchés-et-les-outils-jours-115) | 1–15 | 15 |
| 🟢 2. [Statistiques pour la finance](#bloc-2--statistiques-pour-la-finance-jours-1631) | 16–31 | 16 |
| 🟢 3. [Le temps, les taux et les obligations](#bloc-3--le-temps-les-taux-et-les-obligations-jours-3251) | 32–51 | 20 |
| 🟢 4. [Change, matières premières et futures](#bloc-4--change-matières-premières-et-futures-jours-5267) | 52–67 | 16 |
| 🔵 5. [Les options](#bloc-5--les-options-jours-6889) | 68–89 | 22 |
| 🔵 6. [Stratégies de trading et backtest](#bloc-6--stratégies-de-trading-et-backtest-jours-90111) | 90–111 | 22 |
| 🔵 7. [Portefeuille et facteurs](#bloc-7--portefeuille-et-facteurs-jours-112132) | 112–132 | 21 |
| 🟠 8. [Greeks et couverture](#bloc-8--greeks-et-couverture-jours-133154) | 133–154 | 22 |
| 🟠 9. [Trading de volatilité](#bloc-9--trading-de-volatilité-jours-155175) | 155–175 | 21 |
| 🟠 10. [Gestion des risques](#bloc-10--gestion-des-risques-jours-176197) | 176–197 | 22 |
| 🟠 11. [Dérivés de taux et de crédit](#bloc-11--dérivés-de-taux-et-de-crédit-jours-198216) | 198–216 | 19 |
| 🟠 12. [Dérivés de change et de matières premières](#bloc-12--dérivés-de-change-et-de-matières-premières-jours-217226) | 217–226 | 10 |
| 🔴 13. [Méthodes numériques](#bloc-13--méthodes-numériques-jours-227246) | 227–246 | 20 |
| 🔴 14. [Modèles de volatilité](#bloc-14--modèles-de-volatilité-jours-247266) | 247–266 | 20 |
| 🔴 15. [Options exotiques](#bloc-15--options-exotiques-jours-267281) | 267–281 | 15 |
| 🔴 16. [Produits structurés](#bloc-16--produits-structurés-jours-282296) | 282–296 | 15 |
| 🔴 17. [Microstructure et trading algorithmique](#bloc-17--microstructure-et-trading-algorithmique-jours-297311) | 297–311 | 15 |
| 🔴 18. [Stratégies quantitatives avancées](#bloc-18--stratégies-quantitatives-avancées-jours-312325) | 312–325 | 14 |
| 🔴 19. [Machine learning en finance](#bloc-19--machine-learning-en-finance-jours-326340) | 326–340 | 15 |
| 🔴 20. [Le métier et le projet final](#bloc-20--le-métier-et-le-projet-final-jours-341365) | 341–365 | 25 |

Rythme indicatif : un notebook par jour ; les projets 🧩 réutilisent les outils des jours précédents.

---

## 🟢 Niveau 1 — Débutant

### Bloc 1 — Les marchés et les outils (jours 1–15)

- [x] **Jour 1** — [Les marchés financiers et leurs classes d'actifs](001_marches_financiers_classes_actifs.ipynb) : à quoi servent les marchés, qui y intervient, 8 classes d'actifs (action, indice, change, crypto, or, pétrole, taux, VIX), rendement, volatilité, drawdown · *premiers outils : yfinance, pandas, NumPy, Matplotlib*
- [x] **Jour 2** — [Ordres, positions et P&L](002_ordres_positions_pnl.ipynb) : ordre, notionnel, frais, prix de revient, P&L réalisé et latent, poids d'un portefeuille · *les bases de Python : types, listes, dictionnaires, boucles, fonctions, erreurs, classes*
- [x] **Jour 3** — [Risque et diversification d'un portefeuille](003_risque_diversification_portefeuille.ipynb) : covariance, corrélation, matrice de covariance, risque d'un portefeuille, limite de la diversification · *NumPy : tableaux, vectorisation, broadcasting, produit matriciel*
- [x] **Jour 4** — [Comment fonctionne un marché](004_carnet_ordres_liquidite.ipynb) : carnet d'ordres, bid/ask, spread, ordres au marché et à cours limité, teneurs de marché, liquidité · *classes, files de priorité, simulation d'un carnet d'ordres*
- [x] **Jour 5** — [Les actions](005_actions_dividendes_splits_valorisation.ipynb) : capitalisation, dividendes, splits, prix ajusté, rendement total, valorisation (PER) · *pandas I : OHLCV, index de dates, nettoyage*
- [x] **Jour 6** — [Les indices et les ETF](006_indices_etf_ponderation.ipynb) : pondération par capitalisation, par prix ou équipondérée, rebalancement, tracking error · *pandas II : `groupby`, `merge`, `resample`*
- [x] **Jour 7** — [Rendement et risque d'un actif](007_distribution_rendements_queues_epaisses.ipynb) : distributions, moments, queues épaisses, Jarque-Bera, QQ-plot · *`scipy.stats`, Seaborn*
- [ ] **Jour 8** — Mesurer une performance : Sharpe, Sortino, Calmar, information ratio, drawdowns (profondeur, durée, récupération) · *écrire son propre module `utils.py`*
- [ ] **Jour 9** — La salle de marché : front, middle et back office, sales, traders, structureurs, quants, brokers, bourses, chambres de compensation, cycle de vie d'un trade · *classes : modéliser un trade de sa saisie à son règlement*
- [ ] **Jour 10** — La journée de bourse : fixing d'ouverture et de clôture, enchères, horaires, coupe-circuits, pas de cotation · *pandas : données intraday, fuseaux horaires (`tz_convert`)*
- [ ] **Jour 11** — Les marchés actions européens : CAC 40, Euro Stoxx 50, DAX, comparaison avec les États-Unis, performance en devise locale et en euros · *pandas : jointure multi-marchés, calendriers de bourse*
- [ ] **Jour 12** — Rendements composés et annualisation : moyenne arithmétique et géométrique, effet de la volatilité sur la croissance (*volatility drag*) · *NumPy : produits cumulés, logarithmes*
- [ ] **Jour 13** — La corrélation dans le temps : corrélations glissantes, corrélations en crise, bêta glissant · *pandas : `rolling().corr()`*
- [ ] **Jour 14** — Visualiser des données de marché : chandeliers, volumes, cartes de chaleur, petits multiples · *Plotly et Seaborn*
- [ ] **Jour 15** — Données de marché : sources, API, stockage, qualité, données manquantes et aberrantes · *`requests`, Parquet, SQLite*

### Bloc 2 — Statistiques pour la finance (jours 16–31)

- [ ] **Jour 16** — Probabilités pour la finance : variable aléatoire, espérance, variance, lois discrètes et continues, loi des grands nombres · *`scipy.stats`, simulation*
- [ ] **Jour 17** — La loi log-normale des prix : pourquoi un prix ne peut pas être négatif, rendements log-normaux, médiane et moyenne · *`scipy.stats.lognorm`*
- [ ] **Jour 18** — Estimer un rendement espéré : erreur standard, intervalle de confiance, pourquoi la moyenne est si difficile à estimer · *bootstrap avec NumPy*
- [ ] **Jour 19** — Tests d'hypothèse : une stratégie gagne-t-elle vraiment ? test de Student, p-value, tests multiples · *`scipy.stats.ttest_1samp`*
- [ ] **Jour 20** — La régression linéaire : moindres carrés, $R^2$, résidus, significativité des coefficients · *statsmodels : `OLS`*
- [ ] **Jour 21** — Le CAPM : bêta, alpha, risque systématique et spécifique, security market line · *statsmodels : régression, tests statistiques*
- [ ] **Jour 22** — Le hasard des prix : marche aléatoire, mouvement brownien, mouvement brownien géométrique, loi log-normale · *`numpy.random`, simulation*
- [ ] **Jour 23** — Le lemme d'Itô expliqué simplement : pourquoi $-\sigma^2/2$, du calcul différentiel au calcul stochastique · *simulation et vérification numérique*
- [ ] **Jour 24** — La méthode de Monte Carlo : principe, convergence, intervalles de confiance, réduction de variance · *vectorisation avancée*
- [ ] **Jour 25** — Simuler des actifs corrélés : décomposition de Cholesky · *`numpy.linalg`*
- [ ] **Jour 26** — Estimer la volatilité : historique, EWMA, Parkinson, Garman-Klass · *fenêtres glissantes, `ewm`*
- [ ] **Jour 27** — Séries temporelles : stationnarité, autocorrélation, test ADF, retour à la moyenne · *statsmodels : `adfuller`, `acf`*
- [ ] **Jour 28** — Prévoir les rendements ? Modèles AR, MA et ARMA, efficience des marchés · *statsmodels : `ARIMA`*
- [ ] **Jour 29** — Premier pas en risque : Value at Risk et Expected Shortfall · *quantiles, `scipy.stats`*
- [ ] **Jour 30** — Les facteurs de marché : analyse en composantes principales des actions et des taux · *scikit-learn : `PCA`*
- [ ] **Jour 31** — 🧩 Projet : rapport quantitatif complet sur un univers d'actions · *réutilisation de `utils.py`*

### Bloc 3 — Le temps, les taux et les obligations (jours 32–51)

- [ ] **Jour 32** — Le temps et l'argent : intérêts simples, composés et continus, actualisation, VAN, TRI · *`scipy.optimize.brentq` (recherche de racines)*
- [ ] **Jour 33** — Les conventions de marché : bases de calcul (Act/360, 30/360), jours ouvrés, calendriers, règles d'ajustement des dates · *pandas : `offsets`, `holidays`*
- [ ] **Jour 34** — Le marché monétaire : taux au jour le jour, €STR, SOFR, Euribor, certificats de dépôt · *données de la BCE et de la Fed*
- [ ] **Jour 35** — Les banques centrales : taux directeurs, assouplissement quantitatif, anticipations de marché · *pandas : séries macroéconomiques*
- [ ] **Jour 36** — Les obligations : coupon, prix, taux actuariel, prix pied de coupon et coupon couru · *dataclasses, calendriers de dates*
- [ ] **Jour 37** — Le rendement d'une obligation : taux actuariel, rendement courant, relation prix-taux, rendement d'un portefeuille obligataire · *`scipy.optimize`*
- [ ] **Jour 38** — Duration et convexité : mesurer le risque de taux · *dérivées numériques, vectorisation*
- [ ] **Jour 39** — Couvrir le risque de taux : DV01, couverture d'un portefeuille obligataire, immunisation · *algèbre linéaire NumPy*
- [ ] **Jour 40** — La courbe des taux I : taux zéro-coupon et bootstrapping · *`scipy.optimize`*
- [ ] **Jour 41** — La courbe des taux II : interpolation, modèles de Nelson-Siegel et Svensson · *`scipy.interpolate`, `scipy.optimize.least_squares`*
- [ ] **Jour 42** — Taux forward et anticipations : taux forward implicites, théorie des anticipations, prime de terme · *NumPy*
- [ ] **Jour 43** — Les obligations d'État : OAT, Bund, Treasuries, spreads souverains, adjudications · *pandas : données de taux souverains*
- [ ] **Jour 44** — Les obligations indexées sur l'inflation : OATi, TIPS, point mort d'inflation · *pandas*
- [ ] **Jour 45** — Le risque de crédit : spread de crédit, probabilité de défaut, taux de recouvrement, introduction aux CDS · *pandas, courbes de crédit*
- [ ] **Jour 46** — Les obligations d'entreprise : notations, investment grade et high yield, spreads et défauts historiques · *pandas : matrices de transition de notation*
- [ ] **Jour 47** — Le repo et le financement : prise en pension, décote (*haircut*), taux repo, titres « spéciaux » · *simulation de flux*
- [ ] **Jour 48** — Les futures de taux : Bund, T-Note, livrable le moins cher (*cheapest-to-deliver*), facteur de conversion · *pandas*
- [ ] **Jour 49** — Les swaps de taux I : jambe fixe et jambe variable, taux de swap, valorisation · *dataclasses, échéanciers*
- [ ] **Jour 50** — Les swaps de taux II : courbe OIS, actualisation multi-courbes, DV01 d'un swap · *NumPy*
- [ ] **Jour 51** — 🧩 Projet : pricer et gérer un portefeuille obligataire · *module de courbes réutilisable*

### Bloc 4 — Change, matières premières et futures (jours 52–67)

- [ ] **Jour 52** — Le change (FX) : cotations, cross-rates, marché au comptant, acteurs du marché des changes · *pandas multi-séries*
- [ ] **Jour 53** — Le forward de change : parité des taux couverte, points de terme, swaps de change · *NumPy*
- [ ] **Jour 54** — Le carry trade : parité des taux non couverte, backtest du carry sur les devises · *backtest vectorisé simple*
- [ ] **Jour 55** — Forwards et futures : appels de marge, cost of carry, base · *simulation d'un compte de marge*
- [ ] **Jour 56** — Les futures sur indice actions : prix théorique, base, arbitrage cash-and-carry · *pandas : alignement futures et indice*
- [ ] **Jour 57** — Le roll des futures : contango, backwardation, séries continues, rendement de roll · *Plotly : courbes de futures interactives*
- [ ] **Jour 58** — Les matières premières I : pétrole et gaz, stockage, convenience yield · *pandas*
- [ ] **Jour 59** — Les matières premières II : or, métaux, produits agricoles, saisonnalité · *`groupby` par mois*
- [ ] **Jour 60** — Les cryptomonnaies : marché au comptant, perpétuels, taux de financement (*funding*), volatilité · *API publiques*
- [ ] **Jour 61** — Les ETF à effet de levier et inverses : rebalancement quotidien et érosion · *simulation*
- [ ] **Jour 62** — Le forward d'une action : dividendes, taux, coût d'emprunt du titre (*repo*), prix forward juste · *dataclasses*
- [ ] **Jour 63** — Le prêt-emprunt de titres et la vente à découvert : frais d'emprunt, rappel des titres, short squeeze · *pandas*
- [ ] **Jour 64** — Les equity swaps et total return swaps : exposition synthétique, financement · *échéanciers de flux*
- [ ] **Jour 65** — Les dividendes futures et les swaps de dividendes : le dividende comme actif négociable · *pandas*
- [ ] **Jour 66** — Le VIX et ses futures : ce que mesure le VIX, structure par terme · *pandas, Plotly*
- [ ] **Jour 67** — 🧩 Projet : tableau de bord multi-actifs (actions, taux, change, matières premières) · *Plotly : dashboard, réutilisation de `utils.py`*

---

## 🔵 Niveau 2 — Intermédiaire

### Bloc 5 — Les options (jours 68–89)

- [ ] **Jour 68** — Les options : call, put, prime, strike, échéance, moneyness, vocabulaire du desk · *Matplotlib : profils de payoff*
- [ ] **Jour 69** — Payoffs et P&L : acheteur et vendeur, à l'échéance et avant, levier d'une option · *NumPy : vectorisation des payoffs*
- [ ] **Jour 70** — La parité call-put · *vérification sur données réelles*
- [ ] **Jour 71** — Les bornes d'arbitrage et l'exercice anticipé : options européennes et américaines · *tests sur une chaîne réelle*
- [ ] **Jour 72** — Lire une chaîne d'options réelle : prix, volumes, open interest, volatilité implicite affichée · *yfinance `option_chain`, pandas*
- [ ] **Jour 73** — Le marché des options : listées et OTC, Eurex, CBOE, spécifications des contrats, teneurs de marché d'options · *pandas*
- [ ] **Jour 74** — Le modèle binomial à une période : réplication, probabilité risque-neutre · *NumPy*
- [ ] **Jour 75** — Le modèle de Cox-Ross-Rubinstein : arbre à plusieurs périodes · *arbres en NumPy*
- [ ] **Jour 76** — Du binomial à Black-Scholes : convergence, oscillations, choix du nombre de pas · *NumPy, Matplotlib*
- [ ] **Jour 77** — Black-Scholes I : hypothèses, portefeuille de couverture, équation aux dérivées partielles · *SymPy : calcul symbolique*
- [ ] **Jour 78** — Black-Scholes II : formule fermée, propriétés, limites du modèle · *`scipy.stats.norm`, fonctions vectorisées*
- [ ] **Jour 79** — Lire la formule de Black-Scholes : $N(d_1)$, $N(d_2)$ et probabilité d'exercice · *`scipy.stats.norm`*
- [ ] **Jour 80** — Black-Scholes avec dividendes : Merton, dividendes discrets, modèle de Black pour les futures · *NumPy*
- [ ] **Jour 81** — L'évaluation risque-neutre : espérance actualisée, Feynman-Kac, Monte Carlo et EDP donnent le même prix · *Monte Carlo*
- [ ] **Jour 82** — La volatilité implicite : définition, Newton-Raphson et méthode de Brent · *`scipy.optimize`*
- [ ] **Jour 83** — Smile, skew et surface de volatilité sur des données réelles · *Plotly : surfaces 3D*
- [ ] **Jour 84** — Volatilité réalisée et volatilité implicite : la prime de risque de volatilité · *pandas*
- [ ] **Jour 85** — Stratégies d'options I : spreads verticaux, risk reversals, collars · *classes : un constructeur de stratégies*
- [ ] **Jour 86** — Stratégies d'options II : straddles, strangles, butterflies, condors · *réutilisation du constructeur*
- [ ] **Jour 87** — Les calendar spreads et la structure par terme de la volatilité · *NumPy*
- [ ] **Jour 88** — L'assurance de portefeuille : put protectif et CPPI · *backtest*
- [ ] **Jour 89** — 🧩 Projet : pricer d'options multi-méthodes (binomial, Black-Scholes, Monte Carlo)

### Bloc 6 — Stratégies de trading et backtest (jours 90–111)

- [ ] **Jour 90** — Construire un moteur de backtest vectorisé : signaux, positions, P&L · *pandas avancé*
- [ ] **Jour 91** — Les biais de backtest : look-ahead, survivorship, data snooping
- [ ] **Jour 92** — Coûts de transaction, slippage et turnover
- [ ] **Jour 93** — Momentum time-series : croisement de moyennes mobiles
- [ ] **Jour 94** — Trend following multi-actifs : breakouts de Donchian
- [ ] **Jour 95** — Momentum cross-sectional : classement d'un univers d'actions
- [ ] **Jour 96** — Mean reversion : z-score, bandes de Bollinger, RSI
- [ ] **Jour 97** — Le retournement à court terme : effet hebdomadaire et mensuel · *backtest*
- [ ] **Jour 98** — Pairs trading : cointégration d'Engle-Granger et trading du spread · *statsmodels : `coint`*
- [ ] **Jour 99** — Filtre de Kalman : ratio de couverture dynamique
- [ ] **Jour 100** — Saisonnalités : jour de la semaine, fin de mois, overnight et intraday
- [ ] **Jour 101** — Les annonces de résultats : surprise, dérive post-annonce (*post-earnings drift*) · *jointure d'événements*
- [ ] **Jour 102** — Les événements d'indice : entrées, sorties et rebalancements, effet sur les prix · *pandas*
- [ ] **Jour 103** — Dimensionnement des positions : volatility targeting et critère de Kelly
- [ ] **Jour 104** — Levier et financement d'une stratégie : coût du levier, appels de marge · *backtest*
- [ ] **Jour 105** — Piloter le risque d'une stratégie : stop-loss, limites, contrôle du drawdown · *backtest*
- [ ] **Jour 106** — Walk-forward, optimisation des paramètres et deflated Sharpe ratio
- [ ] **Jour 107** — Combiner des signaux : z-scores, pondérations, décorrélation · *pandas*
- [ ] **Jour 108** — Backtest événementiel orienté objet : ordres, exécution, portefeuille · *programmation objet avancée*
- [ ] **Jour 109** — L'exécution des ordres : TWAP, VWAP, implementation shortfall · *simulation*
- [ ] **Jour 110** — Tear sheet : rapport de performance professionnel d'une stratégie
- [ ] **Jour 111** — 🧩 Projet : comparer plusieurs stratégies sur un même univers

### Bloc 7 — Portefeuille et facteurs (jours 112–132)

- [ ] **Jour 112** — Utilité et aversion au risque : pourquoi un investisseur diversifie · *NumPy*
- [ ] **Jour 113** — Théorie de Markowitz : frontière efficiente
- [ ] **Jour 114** — Optimisation sous contraintes : variance minimale, Sharpe maximal · *`scipy.optimize.minimize`, cvxpy*
- [ ] **Jour 115** — L'instabilité de Markowitz : erreurs d'estimation, rééchantillonnage · *simulation*
- [ ] **Jour 116** — Estimer la covariance : shrinkage de Ledoit-Wolf · *scikit-learn : `LedoitWolf`*
- [ ] **Jour 117** — Modèle de Fama-French : régression multi-facteurs
- [ ] **Jour 118** — Les modèles de risque factoriels (type Barra) : exposition, risque spécifique · *NumPy*
- [ ] **Jour 119** — Construire ses facteurs I : value et momentum
- [ ] **Jour 120** — Construire ses facteurs II : low volatility et quality
- [ ] **Jour 121** — Risk parity et budgets de risque
- [ ] **Jour 122** — Modèle de Black-Litterman
- [ ] **Jour 123** — Hierarchical risk parity · *`scipy.cluster`*
- [ ] **Jour 124** — Répliquer un indice avec peu de titres : réplication optimisée · *cvxpy*
- [ ] **Jour 125** — Rebalancement : calendaire ou par seuils, impact des coûts
- [ ] **Jour 126** — Modèles GARCH : estimation et prévision de la volatilité · *`arch`*
- [ ] **Jour 127** — Corrélations dynamiques : modèle DCC-GARCH · *`arch`*
- [ ] **Jour 128** — Attribution de performance : Brinson, attribution factorielle · *pandas*
- [ ] **Jour 129** — Les hedge funds et leurs stratégies : long/short, global macro, event-driven, réplication · *régressions*
- [ ] **Jour 130** — Un portefeuille long/short neutre au marché : bêta, facteurs, exposition nette · *cvxpy*
- [ ] **Jour 131** — Couvrir un portefeuille avec des futures et des options : overlay de couverture · *backtest*
- [ ] **Jour 132** — 🧩 Projet : allocation multi-actifs rebalancée et backtestée

---

## 🟠 Niveau 3 — Avancé

### Bloc 8 — Greeks et couverture (jours 133–154)

- [ ] **Jour 133** — Delta : dérivation, profils selon le spot et la maturité
- [ ] **Jour 134** — Le delta d'un book : delta cash, équivalent en sous-jacent, agrégation · *pandas*
- [ ] **Jour 135** — Couvrir un portefeuille d'actions avec des futures sur indice : couverture par le bêta · *régressions*
- [ ] **Jour 136** — Gamma et convexité
- [ ] **Jour 137** — Vega et sensibilité à la volatilité
- [ ] **Jour 138** — Theta et rho
- [ ] **Jour 139** — L'équation du P&L theta-gamma : gagner quand la volatilité réalisée dépasse l'implicite
- [ ] **Jour 140** — Greeks de second ordre : vanna, volga, charm
- [ ] **Jour 141** — Les greeks des stratégies : profils de risque d'un book d'options · *grilles NumPy*
- [ ] **Jour 142** — Greeks numériques : différences finies
- [ ] **Jour 143** — Greeks par Monte Carlo : méthodes pathwise et likelihood ratio
- [ ] **Jour 144** — Les greeks des options américaines · *arbres*
- [ ] **Jour 145** — Delta hedging discret : simulation et erreur de couverture
- [ ] **Jour 146** — Fréquence de couverture et coûts : modèle de Leland, bandes de couverture · *simulation*
- [ ] **Jour 147** — Couvrir à quelle volatilité ? Couverture à la volatilité implicite ou réalisée · *simulation*
- [ ] **Jour 148** — Couverture delta-gamma
- [ ] **Jour 149** — Couverture delta-vega
- [ ] **Jour 150** — Sticky strike et sticky delta : dynamique du smile et delta corrigé · *NumPy*
- [ ] **Jour 151** — Le risque d'échéance (*pin risk*) : options proches de la monnaie à l'expiration · *simulation*
- [ ] **Jour 152** — Attribution du P&L d'un book d'options par greek
- [ ] **Jour 153** — Le rapport de risque d'un desk d'options : grilles spot × volatilité, scénarios · *pandas, Plotly*
- [ ] **Jour 154** — 🧩 Projet : gérer un book d'options sur un mois simulé

### Bloc 9 — Trading de volatilité (jours 155–175)

- [ ] **Jour 155** — La volatilité comme classe d'actifs : qui achète et qui vend de la volatilité · *pandas*
- [ ] **Jour 156** — Estimateurs de volatilité avancés : volatilité réalisée intraday, Yang-Zhang · *pandas*
- [ ] **Jour 157** — Cônes de volatilité et percentiles : la volatilité implicite est-elle chère ? · *pandas*
- [ ] **Jour 158** — La prime de risque de variance : mesure et persistance
- [ ] **Jour 159** — Les variance swaps : réplication par un portefeuille d'options
- [ ] **Jour 160** — Les volatility swaps et l'ajustement de convexité · *Monte Carlo*
- [ ] **Jour 161** — L'indice VIX : le calcul pas à pas sur une chaîne d'options réelle
- [ ] **Jour 162** — Futures sur VIX et produits indexés sur la volatilité : rendement de roll, VXX · *pandas*
- [ ] **Jour 163** — Les options sur VIX · *pandas*
- [ ] **Jour 164** — La densité risque-neutre : formule de Breeden-Litzenberger, skew et kurtosis implicites · *différences finies*
- [ ] **Jour 165** — La volatilité forward et les calendar spreads · *NumPy*
- [ ] **Jour 166** — La volatilité autour des événements : annonces de résultats, mouvement implicite et réalisé · *pandas*
- [ ] **Jour 167** — Le skew comme signal : ratio put/call, skew et rendements futurs · *backtest*
- [ ] **Jour 168** — Dispersion et corrélation implicite
- [ ] **Jour 169** — Gamma scalping : backtest · *simulation sur données réelles*
- [ ] **Jour 170** — Backtest : covered call et put protectif
- [ ] **Jour 171** — Backtest : vente de volatilité (short straddle, short strangle)
- [ ] **Jour 172** — La couverture des risques extrêmes (*tail hedging*) : coût et efficacité · *backtest*
- [ ] **Jour 173** — Le positionnement des teneurs de marché : exposition gamma (GEX) et effets sur le marché · *pandas*
- [ ] **Jour 174** — Les options à très courte échéance (0DTE) · *pandas*
- [ ] **Jour 175** — 🧩 Projet : une stratégie de volatilité complète, du signal à la couverture

### Bloc 10 — Gestion des risques (jours 176–197)

- [ ] **Jour 176** — Value at Risk : historique, paramétrique, Monte Carlo
- [ ] **Jour 177** — Expected Shortfall et backtesting de VaR (Kupiec, Christoffersen)
- [ ] **Jour 178** — Décomposition du risque : VaR marginale, VaR par composante
- [ ] **Jour 179** — VaR historique filtrée par un GARCH · *`arch`*
- [ ] **Jour 180** — Théorie des valeurs extrêmes : POT et loi de Pareto généralisée
- [ ] **Jour 181** — Copules : modéliser la dépendance entre actifs
- [ ] **Jour 182** — Les mesures de risque cohérentes : sous-additivité, pourquoi la VaR n'en est pas une · *simulation*
- [ ] **Jour 183** — Le risque de concentration et de corrélation · *NumPy*
- [ ] **Jour 184** — Stress tests : scénarios historiques (2008, 2020, 2022) et hypothétiques
- [ ] **Jour 185** — Stress tests inversés : quels scénarios font perdre une somme donnée ? · *`scipy.optimize`*
- [ ] **Jour 186** — Régimes de marché : modèles de Markov cachés · *`hmmlearn`*
- [ ] **Jour 187** — Risque de liquidité et impact de marché : modèle d'Almgren-Chriss
- [ ] **Jour 188** — Risque d'un book d'options : VaR delta-gamma, Cornish-Fisher, stress tests sur spot et volatilité
- [ ] **Jour 189** — Le risque de modèle : incertitude sur les paramètres, réserves de modèle · *Monte Carlo*
- [ ] **Jour 190** — Le risque de contrepartie : exposition attendue, exposition potentielle future · *Monte Carlo*
- [ ] **Jour 191** — CVA, DVA et les XVA · *Monte Carlo*
- [ ] **Jour 192** — Les marges : chambres de compensation, marge initiale et marge de variation, modèle SIMM · *pandas*
- [ ] **Jour 193** — La réglementation : Bâle III, FRTB, Expected Shortfall réglementaire · *pandas*
- [ ] **Jour 194** — Limites de risque et reporting quotidien d'un desk · *pandas, mise en forme automatique*
- [ ] **Jour 195** — Le contrôle du P&L : product control, vérification indépendante des prix, explication du P&L · *pandas*
- [ ] **Jour 196** — Les grandes crises en chiffres : LTCM, 2008, Archegos, leçons pour le risque · *données historiques*
- [ ] **Jour 197** — 🧩 Projet : système de risque d'un portefeuille

### Bloc 11 — Dérivés de taux et de crédit (jours 198–216)

- [ ] **Jour 198** — FRA et futures sur taux court · *dataclasses*
- [ ] **Jour 199** — Construire les courbes OIS et Euribor par bootstrapping · *`scipy.optimize`*
- [ ] **Jour 200** — Caps et floors : modèle de Black, volatilités de caps · *NumPy*
- [ ] **Jour 201** — Les swaptions : modèles de Black et de Bachelier (volatilité normale) · *NumPy*
- [ ] **Jour 202** — Le cube de volatilité des swaptions · *Plotly*
- [ ] **Jour 203** — Les modèles de taux courts : Vasicek et CIR · *simulation*
- [ ] **Jour 204** — Le modèle de Hull-White : calibration sur les swaptions · *`scipy.optimize`*
- [ ] **Jour 205** — Les arbres trinomiaux de taux · *NumPy*
- [ ] **Jour 206** — Introduction aux modèles HJM et LMM · *simulation*
- [ ] **Jour 207** — Les swaps de devises (*cross-currency swaps*) et la base de change · *dataclasses*
- [ ] **Jour 208** — Les swaps d'inflation · *pandas*
- [ ] **Jour 209** — Les obligations remboursables par anticipation (*callable*) et la convexité négative · *arbres*
- [ ] **Jour 210** — Obligations convertibles I : décomposition en obligation et option · *NumPy*
- [ ] **Jour 211** — Obligations convertibles II : pricing par arbre, arbitrage de convertibles · *arbres*
- [ ] **Jour 212** — Le pricing d'un CDS : intensité de défaut, bootstrapping de la courbe de crédit · *`scipy.optimize`*
- [ ] **Jour 213** — Les indices de CDS : iTraxx et CDX · *pandas*
- [ ] **Jour 214** — Le modèle structurel de Merton : l'action comme option sur les actifs de l'entreprise · *`scipy.optimize`*
- [ ] **Jour 215** — CDO et corrélation de défaut : copule gaussienne · *Monte Carlo*
- [ ] **Jour 216** — 🧩 Projet : pricer de produits de taux et de crédit

### Bloc 12 — Dérivés de change et de matières premières (jours 217–226)

- [ ] **Jour 217** — Les options de change : modèle de Garman-Kohlhagen · *NumPy*
- [ ] **Jour 218** — Les conventions du marché des options de change : deltas, ATM, risk reversals et butterflies cotés · *`scipy.optimize`*
- [ ] **Jour 219** — Construire un smile de change : la méthode vanna-volga · *NumPy*
- [ ] **Jour 220** — Options quanto et compo · *Monte Carlo*
- [ ] **Jour 221** — Options sur futures de matières premières : Black-76, saisonnalité de la volatilité · *pandas*
- [ ] **Jour 222** — Modèles de matières premières : retour à la moyenne de Schwartz · *simulation*
- [ ] **Jour 223** — Options sur spread : formules de Margrabe et de Kirk · *Monte Carlo*
- [ ] **Jour 224** — Les produits de couverture de change des entreprises : barrières de change, TARF · *Monte Carlo*
- [ ] **Jour 225** — Les options sur cryptomonnaies : Deribit, smile des cryptos · *API publiques*
- [ ] **Jour 226** — 🧩 Projet : un desk d'options de change

---

## 🔴 Niveau 4 — Expert

### Bloc 13 — Méthodes numériques (jours 227–246)

- [ ] **Jour 227** — Différences finies I : schéma explicite et stabilité · *NumPy*
- [ ] **Jour 228** — Différences finies II : schémas implicite et de Crank-Nicolson · *matrices creuses SciPy*
- [ ] **Jour 229** — Les EDP en deux dimensions : méthode ADI pour le modèle de Heston · *SciPy*
- [ ] **Jour 230** — Différences finies III : conditions aux bords, grilles non uniformes, options à barrière · *SciPy*
- [ ] **Jour 231** — Options américaines I : arbre binomial et frontière d'exercice
- [ ] **Jour 232** — Options américaines II : méthode de Longstaff-Schwartz
- [ ] **Jour 233** — Discrétiser une diffusion : schémas d'Euler et de Milstein, ordre de convergence · *simulation*
- [ ] **Jour 234** — Monte Carlo avancé I : variables antithétiques et variables de contrôle
- [ ] **Jour 235** — Monte Carlo avancé II : quasi-Monte Carlo (suites de Sobol) · *`scipy.stats.qmc`*
- [ ] **Jour 236** — Échantillonnage préférentiel pour les événements rares · *NumPy*
- [ ] **Jour 237** — Accélérer le calcul : compilation à la volée et parallélisation · *Numba, joblib*
- [ ] **Jour 238** — Le pricing par transformée de Fourier : méthode de Carr-Madan · *`numpy.fft`*
- [ ] **Jour 239** — La méthode COS · *NumPy*
- [ ] **Jour 240** — La calibration : moindres carrés non linéaires, minima locaux, régularisation · *`scipy.optimize`*
- [ ] **Jour 241** — La différentiation automatique et l'AAD : des greeks en un seul calcul · *JAX*
- [ ] **Jour 242** — Fiabiliser un pricer : tests unitaires, invariants, tests de non-régression · *pytest*
- [ ] **Jour 243** — Structurer une librairie de pricing : modules, classes, packaging · *`pyproject.toml`*
- [ ] **Jour 244** — QuantLib I : dates, courbes et obligations · *QuantLib*
- [ ] **Jour 245** — QuantLib II : options, processus et surfaces de volatilité · *QuantLib*
- [ ] **Jour 246** — 🧩 Projet : une librairie de pricing testée

### Bloc 14 — Modèles de volatilité (jours 247–266)

- [ ] **Jour 247** — Absence d'arbitrage sur une surface de volatilité : calendrier et butterfly
- [ ] **Jour 248** — La paramétrisation SVI
- [ ] **Jour 249** — La surface SSVI sans arbitrage
- [ ] **Jour 250** — La volatilité locale : formule de Dupire
- [ ] **Jour 251** — Calibrer la volatilité locale : instabilité et lissage
- [ ] **Jour 252** — Le modèle de Heston I : dynamique et simulation
- [ ] **Jour 253** — Le modèle de Heston II : pricing par transformée de Fourier
- [ ] **Jour 254** — Calibration de Heston sur une surface réelle
- [ ] **Jour 255** — Les modèles à sauts : diffusion de Merton
- [ ] **Jour 256** — Le modèle de Bates : volatilité stochastique et sauts · *Fourier*
- [ ] **Jour 257** — Les processus de Lévy : variance gamma · *Fourier*
- [ ] **Jour 258** — Le modèle SABR
- [ ] **Jour 259** — SABR en pratique : calibration et backbone
- [ ] **Jour 260** — La volatilité stochastique locale (LSV) · *Monte Carlo, méthode des particules*
- [ ] **Jour 261** — La volatilité rugueuse : rough Bergomi · *simulation*
- [ ] **Jour 262** — Les modèles à variance forward : modèle de Bergomi · *Monte Carlo*
- [ ] **Jour 263** — La dynamique du smile : forward skew et choix du modèle · *Monte Carlo*
- [ ] **Jour 264** — Le risque de modèle sur les exotiques : une barrière pricée par cinq modèles · *Monte Carlo*
- [ ] **Jour 265** — Les réseaux de neurones pour calibrer : apprendre la fonction de pricing · *PyTorch*
- [ ] **Jour 266** — 🧩 Projet : calibration multi-modèles d'une surface réelle

### Bloc 15 — Options exotiques (jours 267–281)

- [ ] **Jour 267** — Options digitales et réplication par call spread
- [ ] **Jour 268** — Options à barrière I : formules fermées et parité in-out
- [ ] **Jour 269** — Options à barrière II : Monte Carlo, biais de discrétisation et correction de Broadie-Glasserman
- [ ] **Jour 270** — Options asiatiques : moyenne géométrique et arithmétique, variable de contrôle
- [ ] **Jour 271** — Options lookback
- [ ] **Jour 272** — Options à double barrière et options à rebate · *EDP*
- [ ] **Jour 273** — Options sur variance réalisée · *Monte Carlo*
- [ ] **Jour 274** — Options composées et options à choix · *NumPy*
- [ ] **Jour 275** — Options forward start et cliquets · *Monte Carlo*
- [ ] **Jour 276** — Options sur panier et corrélation · *Monte Carlo*
- [ ] **Jour 277** — Options worst-of et best-of · *Monte Carlo*
- [ ] **Jour 278** — Options quanto sur actions · *Monte Carlo*
- [ ] **Jour 279** — Couvrir les exotiques : réplication statique des barrières · *optimisation*
- [ ] **Jour 280** — Les risques des exotiques : gamma de barrière, corrélation, smile · *grilles de risque*
- [ ] **Jour 281** — 🧩 Projet : pricer d'exotiques par Monte Carlo et EDP

### Bloc 16 — Produits structurés (jours 282–296)

- [ ] **Jour 282** — Les produits structurés : émetteurs, distributeurs, marges, réglementation · *pandas*
- [ ] **Jour 283** — Le capital garanti : zéro-coupon et call · *NumPy*
- [ ] **Jour 284** — Le reverse convertible
- [ ] **Jour 285** — Certificats discount et bonus · *NumPy*
- [ ] **Jour 286** — Les produits à participation : Twin-Win, Airbag, Shark · *Monte Carlo*
- [ ] **Jour 287** — L'autocall I : mécanique, Phoenix, mémoire des coupons
- [ ] **Jour 288** — L'autocall II : pricing par Monte Carlo
- [ ] **Jour 289** — L'autocall III : greeks et risques pour le desk (vega, corrélation, dividendes) · *Monte Carlo*
- [ ] **Jour 290** — L'autocall worst-of · *Monte Carlo*
- [ ] **Jour 291** — Structurer : choisir les paramètres pour atteindre un coupon cible · *`scipy.optimize`*
- [ ] **Jour 292** — Le crédit dans les produits structurés : spread de l'émetteur, financement · *NumPy*
- [ ] **Jour 293** — Warrants et turbos · *NumPy*
- [ ] **Jour 294** — Les indices de stratégie et les indices à décrément · *pandas*
- [ ] **Jour 295** — Lire et pricer une vraie term sheet · *Monte Carlo*
- [ ] **Jour 296** — 🧩 Projet : structurer, pricer et couvrir un autocall

### Bloc 17 — Microstructure et trading algorithmique (jours 297–311)

- [ ] **Jour 297** — Les données haute fréquence : ticks, carnets d'ordres, nettoyage · *pandas*
- [ ] **Jour 298** — Mesurer la liquidité : spread effectif et réalisé, mesures d'Amihud et de Roll · *pandas*
- [ ] **Jour 299** — L'impact de marché : la loi en racine carrée · *régressions*
- [ ] **Jour 300** — Le modèle de Kyle : information asymétrique et formation des prix · *simulation*
- [ ] **Jour 301** — Market making : modèle d'Avellaneda-Stoikov
- [ ] **Jour 302** — Market making d'options · *simulation*
- [ ] **Jour 303** — Le déséquilibre du flux d'ordres (*order flow imbalance*) · *pandas*
- [ ] **Jour 304** — Exécution optimale avancée : trajectoires et aversion au risque · *NumPy*
- [ ] **Jour 305** — Fragmentation des marchés : routage des ordres, dark pools · *simulation*
- [ ] **Jour 306** — Les processus de Hawkes : modéliser l'arrivée des ordres · *simulation*
- [ ] **Jour 307** — Simuler un marché avec des agents · *classes*
- [ ] **Jour 308** — L'arbitrage entre un ETF et son panier : création et rachat de parts · *pandas*
- [ ] **Jour 309** — L'arbitrage indice-futures en intraday · *pandas*
- [ ] **Jour 310** — Latence, colocation et trading haute fréquence · *simulation*
- [ ] **Jour 311** — 🧩 Projet : simulateur de market making

### Bloc 18 — Stratégies quantitatives avancées (jours 312–325)

- [ ] **Jour 312** — Arbitrage statistique : eigen-portfolios par ACP
- [ ] **Jour 313** — Arbitrage statistique par résidus factoriels (Avellaneda-Lee) · *statsmodels*
- [ ] **Jour 314** — Le processus d'Ornstein-Uhlenbeck : estimation et seuils de trading optimaux · *`scipy.optimize`*
- [ ] **Jour 315** — Merger arbitrage : prime d'OPA et risque de rupture · *pandas*
- [ ] **Jour 316** — Le trend following des CTA et le « crisis alpha » · *backtest*
- [ ] **Jour 317** — Le carry dans toutes les classes d'actifs · *backtest*
- [ ] **Jour 318** — Value et momentum partout · *backtest*
- [ ] **Jour 319** — Betting against beta · *backtest*
- [ ] **Jour 320** — Les stratégies autour du détachement des dividendes · *backtest*
- [ ] **Jour 321** — Les stratégies systématiques d'options : put-write, collar, indices CBOE · *backtest*
- [ ] **Jour 322** — Les primes de risque alternatives : construire un portefeuille de stratégies · *cvxpy*
- [ ] **Jour 323** — Optimiser un portefeuille en tenant compte des coûts · *cvxpy*
- [ ] **Jour 324** — Les données textuelles : sentiment des actualités et des communiqués · *NLP*
- [ ] **Jour 325** — 🧩 Projet : une stratégie quantitative complète

### Bloc 19 — Machine learning en finance (jours 326–340)

- [ ] **Jour 326** — Machine learning I : features, labels, validation croisée purgée
- [ ] **Jour 327** — Les labels : méthode de la triple barrière, meta-labeling · *pandas*
- [ ] **Jour 328** — Régressions régularisées : Ridge et Lasso pour sélectionner des facteurs · *scikit-learn*
- [ ] **Jour 329** — Arbres de décision et forêts aléatoires · *scikit-learn*
- [ ] **Jour 330** — Machine learning II : gradient boosting pour prédire les rendements, et ses pièges
- [ ] **Jour 331** — Interpréter un modèle : importance des variables, valeurs de Shapley · *SHAP*
- [ ] **Jour 332** — Le clustering : regrouper les actifs et les régimes · *scikit-learn*
- [ ] **Jour 333** — Les réseaux de neurones : premier modèle de prévision · *PyTorch*
- [ ] **Jour 334** — Les réseaux récurrents pour les séries temporelles · *PyTorch*
- [ ] **Jour 335** — Le deep hedging : apprendre à couvrir · *PyTorch*
- [ ] **Jour 336** — L'apprentissage par renforcement pour l'exécution · *simulation*
- [ ] **Jour 337** — Détecter les anomalies : prix aberrants, erreurs de saisie · *scikit-learn*
- [ ] **Jour 338** — Générer des scénarios de marché : bootstrap par blocs, modèles génératifs · *PyTorch*
- [ ] **Jour 339** — Les pièges du machine learning en finance : surapprentissage, non-stationnarité, bilan · *bilan chiffré*
- [ ] **Jour 340** — 🧩 Projet : un modèle de machine learning évalué sans biais

### Bloc 20 — Le métier et le projet final (jours 341–365)

- [ ] **Jour 341** — Une journée sur un desk equity derivatives : flux clients, axes, positions · *synthèse*
- [ ] **Jour 342** — Coter un deal client : bid/ask d'une option OTC, marge commerciale · *pricer réutilisé*
- [ ] **Jour 343** — Le risque dividende d'un book · *pandas*
- [ ] **Jour 344** — Le risque repo et d'emprunt de titres d'un book · *pandas*
- [ ] **Jour 345** — Couvrir le vega par maturité et par strike : buckets de vega · *NumPy*
- [ ] **Jour 346** — Le book de corrélation : risques des worst-of et de la dispersion · *Monte Carlo*
- [ ] **Jour 347** — La couverture macro d'un book : indices et paniers · *régressions*
- [ ] **Jour 348** — Les ajustements de valorisation : réserves de bid/ask, de modèle et de liquidité · *pandas*
- [ ] **Jour 349** — Les données d'un desk : base de trades et requêtes · *SQL, SQLite*
- [ ] **Jour 350** — Un pricer en service : exposer une API de pricing · *FastAPI*
- [ ] **Jour 351** — Un tableau de bord de desk interactif · *Streamlit*
- [ ] **Jour 352** — Lire un article de recherche et le reproduire · *synthèse*
- [ ] **Jour 353** — Questions d'entretien quant I : probabilités · *simulation pour vérifier*
- [ ] **Jour 354** — Questions d'entretien quant II : pricing, greeks et code · *synthèse*
- [ ] **Jour 355** — Projet final I : cahier des charges du mini-desk quant
- [ ] **Jour 356** — Projet final II : données et courbes de marché
- [ ] **Jour 357** — Projet final III : surface de volatilité et pricer
- [ ] **Jour 358** — Projet final IV : book d'options et greeks
- [ ] **Jour 359** — Projet final V : stratégie de couverture
- [ ] **Jour 360** — Projet final VI : stratégie systématique
- [ ] **Jour 361** — Projet final VII : risque, VaR et stress tests
- [ ] **Jour 362** — Projet final VIII : attribution du P&L et reporting
- [ ] **Jour 363** — Projet final IX : backtest complet sur un an
- [ ] **Jour 364** — Bilan : la carte de toutes les notions du programme · *graphe de dépendances*
- [ ] **Jour 365** — 🏁 Projet final : le mini-desk quant complet (stratégie, pricing, couverture et risque)
