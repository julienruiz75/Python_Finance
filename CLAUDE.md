# CLAUDE.md — 365 notebooks : de zéro à quant trader

> Ce fichier explique tout le projet à Claude Code. Lis-le en entier avant chaque session.

## 1. Le projet en une phrase

Créer **un notebook Jupyter par jour pendant 365 jours** : chaque notebook est **un cours complet sur une seule notion** de finance de marché et de finance quantitative, du niveau débutant jusqu'au niveau quant trader, et se termine par **des questions d'entretien quant trading avec leurs réponses**.

## 2. Pour qui

- **Julien**, étudiant en MSc ingénierie financière et mathématiques appliquées (CY Tech), stagiaire en salle de marché equity derivatives (BNP Paribas, Exchange Traded Solutions : warrants, turbos, certificats).
- Objectif : **devenir quant trader** et être excellent en entretien.
- Langue : **tout en français** (texte, commentaires du code, titres des graphiques). Les termes techniques anglais usuels (delta, smile, market making…) restent en anglais. **Dès qu'un terme anglais est celui qu'on emploie sur les desks, même en France, on l'utilise plutôt que la traduction**, dans le texte comme dans les graphiques : long / short (long call, short put, short forward, position short), spread, market maker, market order, limit order, stop order, stop-limit, strike, breakeven, hedge / hedging, total return.
- Le repo est public sur GitHub (compte `julienruiz75`) : c'est aussi une vitrine pour les recruteurs. La qualité de rédaction et de rendu visuel compte.

## 3. Le plan

- Le plan complet est dans **`plan_365_quant_trader.csv`**, une ligne par jour, colonnes :
  `Jour, Niveau, Mois, Semaine, Thème du mois, Notebook, Notions & maths, Visualisation phare, Statut`.
- La liste des 365 notions est aussi en annexe à la fin de ce fichier.
- **Un jour = une notion.** Pas de projets, pas de récaps : uniquement des cours.
- Progression en 5 niveaux :

| Niveau | Jours | Contenu | Exigence |
|---|---|---|---|
| Bases | 1–59 | Marchés, instruments, rendements, probas, stats, séries temporelles | Partir de zéro, beaucoup d'intuition, maths expliquées pas à pas |
| Intermédiaire | 60–120 | Taux & fixed income, calcul stochastique, Black-Scholes, méthodes numériques | Dérivations complètes, premières implémentations sérieuses |
| Avancé | 121–212 | Greeks & hedging, volatilité (SVI, Dupire, Heston, SABR), exotiques & structurés | Niveau desk de dérivés, rigueur mathématique |
| Expert | 213–304 | Portefeuille & risque, stratégies systématiques & backtesting, microstructure & market making | Niveau recherche quant, code réutilisable et robuste |
| Quant trader | 305–365 | Machine learning pour le trading, quant trading avancé (vol arb, dispersion, delta one, cross-asset) | Niveau professionnel, vision trading et risque |

## 4. Structure du repo

```
.
├── CLAUDE.md                     # ce fichier
├── plan_365_quant_trader.csv     # le plan (source de vérité)
├── README.md                     # vitrine : présentation + tableau d'avancement
├── requirements.txt
├── src/quantlib/                 # fonctions réutilisées d'un jour à l'autre
│   ├── style.py                  # thème graphique commun (obligatoire)
│   ├── data.py                   # chargement de données (yfinance, cache)
│   ├── pricing.py, stats.py, ... # ajoutés au fil des jours
├── data/                         # cache local (ignoré par git si volumineux)
└── notebooks/
    ├── mois_01/
    │   ├── jour_001_outils-du-quant.ipynb
    │   └── ...
    └── mois_12/
```

- Nom de fichier : `notebooks/mois_XX/jour_NNN_<titre-court-en-kebab-case>.ipynb`.
- Quand une fonction sera réutilisée plus tard (pricer BS, simulateur de GBM, bootstrap de courbe…), la mettre dans `src/quantlib/` avec docstring et type hints, et l'importer dans les notebooks suivants plutôt que la recopier.

## 5. Quand je dis « notebook du jour N »

1. Lire la ligne N du CSV (et jeter un œil aux 2–3 jours précédents pour assurer la continuité).
2. Créer le notebook selon la structure de la section 6.
3. L'exécuter de haut en bas : **zéro erreur**, toutes les sorties et graphiques présents.
4. Mettre le `Statut` du jour à `Fait` dans le CSV et mettre à jour le tableau d'avancement du README.
5. Commit `Jour NNN : <titre>` puis push.

Autres commandes possibles :
- « notebooks du jour N à M » → enchaîner dans l'ordre, un commit par jour.
- « revois le jour N » → relire, corriger, améliorer, re-exécuter.

## 6. Structure obligatoire de chaque notebook

Chaque notebook est un **cours autonome** qui se lit comme un chapitre de livre.

1. **En-tête** : `# Jour N — <titre>`, niveau, thème du mois, durée de lecture estimée.
2. **Objectifs** : 3 à 5 puces simples (sans phrase d'introduction du type « je saurai… », sans numéros). **Prérequis** : les jours précédents utiles (avec leur numéro).
3. **Intuition** : l'idée en mots simples, avec un exemple concret de marché (si possible lié aux equity derivatives ou aux produits de bourse).
4. **Théorie et maths** :
   - définitions précises, formules en LaTeX (`$...$` et `$$...$$`) ;
   - dérivations **pas à pas**, sans sauter d'étape, avec une phrase d'explication entre chaque ligne ;
   - hypothèses, limites, cas particuliers.
5. **Implémentation Python** : code propre, commenté, fonctions avec docstrings ; vérifier les résultats (cas limites, comparaison avec une formule fermée ou une valeur connue).
6. **Visualisations** : la *Visualisation phare* indiquée dans le plan **plus** d'autres graphiques utiles (voir section 7).
7. **Application** : sur données réelles (yfinance) ou simulées réalistes, avec interprétation des résultats.
8. **À retenir** : 5 à 8 points clés en liste.
9. **Questions d'entretien quant trading** : 6 à 10 questions sur la notion du jour, du plus simple au plus dur, mélangeant :
   - questions d'intuition (« pourquoi… ? ») ;
   - calcul de tête ou estimation rapide ;
   - piège classique ;
   - question d'approfondissement posée par un intervieweur exigeant.

   Format : chaque question dans une cellule Markdown `### Question k`, puis la réponse dans la cellule suivante `**Réponse**` — détaillée, avec le raisonnement, les calculs et, si utile, une vérification en code.
10. **Pour aller plus loin** : 2 à 3 références (livres, papiers de référence).

Longueur indicative : 25 à 50 cellules. Plus long au niveau Expert/Quant trader si la notion l'exige.

## 7. Style graphique

- Tous les notebooks importent le thème commun : `from quantlib.style import apply_style; apply_style()`.
- **Choisir pour chaque graphique la bibliothèque la plus lisible**, sans en privilégier une par défaut :
  - **Plotly** quand l'interaction apporte de l'information : longues séries réelles (survol pour lire date et valeur, zoom, curseur de période), nombreuses séries à comparer, chandeliers, sliders sur un paramètre, 3D (surfaces de vol, greeks, courbes de taux dans le temps) ;
  - **Matplotlib** pour les figures explicatives annotées, les schémas, les courbes théoriques et les comparaisons multi-panneaux statiques ;
  - **seaborn** (au-dessus de Matplotlib) pour les graphiques statistiques : distributions avec densité, boîtes à moustaches avec points, heatmaps annotées, régressions.
  - Les figures Plotly s'affichent sur GitHub en image fixe : elles doivent rester lisibles sans interaction (pas de treemap à petites cases, pas de texte minuscule).
- Thème clair élégant et cohérent sur les 365 jours : **fond blanc**, une palette fixe de 6 couleurs soutenues (bleu, rouge, or, vert, violet, orange), texte gris très foncé, police lisible, grilles discrètes. Pas de fond noir.
- Chaque graphique a : un titre, des axes nommés avec unités, une légende si plusieurs séries, et une phrase d'interprétation juste en dessous.
- **Légendes hors du tracé** : au-dessus du graphique (helper `legende(ax, ...)` de `quantlib.style` en Matplotlib, légende horizontale au-dessus ou en dessous en Plotly), jamais posées sur les courbes.
- **Aucun texte sur une courbe** : annotations placées dans une zone vide, avec une flèche si besoin ; les précisions longues vont en note sous le graphique (`note(ax, ...)`).
- Zone de tracé gris très clair sur fond blanc, grille blanche, pas de cadre ; remplissages sous les courbes en dégradé (`degrade(ax, ...)` en Matplotlib, `fillgradient` en Plotly) ; titres en gras à gauche.
- Préférer les sliders/animations Plotly quand ils aident à comprendre un paramètre (vol, maturité, corrélation…).
- Pas de graphique décoratif : chaque figure doit expliquer quelque chose.

## 8. Règles de qualité

- **Continuité** : ne jamais utiliser une notion qui n'a pas encore été vue, sauf en l'introduisant clairement dans le notebook.
- **Exactitude** : formules vérifiées, conventions précisées (base de jours, annualisation √252, taux continus vs discrets…).
- **Reproductibilité** : `np.random.seed(...)` ou `np.random.default_rng(seed)` ; données téléchargées mises en cache dans `data/`.
- Si yfinance échoue, basculer sur des données simulées réalistes et le signaler dans le texte.
- Code lisible plutôt que court ; noms de variables explicites ; pas de cellule de plus de ~40 lignes.
- Stack : `numpy, pandas, scipy, matplotlib, plotly, yfinance, statsmodels, scikit-learn, arch, networkx`, puis `torch` à partir du niveau Quant trader. Ajouter toute nouvelle dépendance à `requirements.txt`.

## 9. README.md (vitrine)

Maintenir un README avec : présentation du projet, les 5 niveaux, et un tableau d'avancement (jour, notion, niveau, lien vers le notebook). Ajouter de temps en temps une image d'une des plus belles visualisations.

---

## Annexe — Les 365 notions


### Mois 1 — Fondamentaux des marchés & stack Python (Bases)

- **J1** Les outils du quant : Python, Jupyter, Git — Environnement, notebooks, versionnage, style graphique
- **J2** Qu'est-ce qu'un marché financier ? — Buy-side / sell-side, primaire / secondaire, OTC vs bourse, rôle d'un trader
- **J3** Les classes d'actifs — Actions, taux, FX, matières premières, crédit, crypto ; tailles de marché
- **J4** Récupérer et manipuler des prix — OHLCV, index temporel pandas, resampling, données manquantes
- **J5** Rendements simples vs log — r = P_t/P_{t-1} − 1 ; ln(P_t/P_{t-1}) ; additivité temporelle
- **J6** Valeur temps de l'argent — Capitalisation discrète/continue, (1+r)^n, e^{rT}, VAN, TRI
- **J7** Panorama des produits dérivés — Forwards, futures, options, swaps : rôle, usages, tailles de marché
- **J8** Actions, dividendes et indices — Prix ajusté, splits, indice pondéré par capitalisation
- **J9** Le carnet d'ordres et les types d'ordres — Bid/ask, ordre limite, marché, stop, priorité prix-temps
- **J10** Coûts de transaction — Demi-spread, slippage, commission, impact
- **J11** Volatilité historique — Écart-type annualisé σ√252, fenêtres glissantes, EWMA
- **J12** Covariance et corrélation — Matrice Σ, Pearson vs Spearman, corrélation glissante
- **J13** Vente à découvert, levier et marge — P&L long/short, appel de marge, coût d'emprunt
- **J14** Ratio de Sharpe et mesures de base — Sharpe, rendement ajusté du risque, annualisation
- **J15** Forwards : pricing par arbitrage — F = S·e^{(r−q)T}, cash-and-carry
- **J16** Futures : marking-to-market, base, roll — Base F − S, contango / backwardation
- **J17** Swaps de taux : introduction — Jambe fixe / variable, valeur d'un swap
- **J18** Options : calls et puts — Payoff max(S−K,0), prime, moneyness, vocabulaire
- **J19** Stratégies optionnelles — Spreads, straddle, strangle, butterfly, condor
- **J20** Parité call-put et bornes d'arbitrage — C − P = S − K·e^{−rT}, bornes inf/sup
- **J21** Absence d'arbitrage et loi du prix unique — AOA, portefeuilles de réplication, dominance
- **J22** Produits de bourse : warrants, turbos, certificats — Levier, ratio (parité), barrière KO, financement
- **J23** Marché des changes — Cotations, cross, parité des taux couverte F = S(1+r_d)/(1+r_f)
- **J24** Matières premières — Coût de stockage, convenience yield, F = S·e^{(r+u−y)T}
- **J25** ETF : création/rachat et arbitrage — NAV, prime/décote, rôle des market makers
- **J26** Benchmarks et tracking — Tracking error, information ratio
- **J27** Macro et marchés — Banques centrales, inflation, calendrier éco, event study
- **J28** Volumes, open interest et positionnement — Lecture des volumes, OI, rapports COT
- **J29** Python pro pour la finance — Fonctions, classes, typage, dataclasses, pytest
- **J30** Compensation et risque de contrepartie — Chambres de compensation (CCP), marges initiales et de variation, défaut

### Mois 2 — Probabilités, statistiques & séries temporelles (Bases)

- **J31** Probabilités et Bayes — Espace probabilisé, conditionnement, formule de Bayes
- **J32** Lois discrètes — Bernoulli, binomiale, Poisson ; E[X], Var[X]
- **J33** Lois continues — Normale, lognormale, exponentielle ; densité, CDF
- **J34** Moments : skew et kurtosis — Moments d'ordre 3 et 4, interprétation en finance
- **J35** Loi des grands nombres et TCL — Convergence en loi, vitesse √n
- **J36** Queues épaisses — Student-t, QQ-plot, Jarque-Bera, crashs
- **J37** Fonctions génératrices et caractéristiques — MGF, fonction caractéristique, moments
- **J38** Estimation : MLE et méthode des moments — Log-vraisemblance, propriétés asymptotiques
- **J39** Intervalles de confiance et bootstrap — Rééchantillonnage, IC percentile
- **J40** Tests d'hypothèse — p-value, erreurs I/II, puissance, tests multiples
- **J41** Régression linéaire (OLS) — β = (X'X)⁻¹X'y, R², hypothèses
- **J42** Bêta et CAPM empirique — Régression sur le marché, alpha de Jensen
- **J43** Diagnostic de régression — Hétéroscédasticité, autocorrélation, Newey-West
- **J44** Espérance conditionnelle — E[X|Y], tour property, meilleur prédicteur
- **J45** Algèbre linéaire pour la finance — Valeurs/vecteurs propres, décomposition spectrale, Cholesky
- **J46** ACP sur la courbe des taux — Level, slope, curvature ; variance expliquée
- **J47** Copules et dépendance — Gaussienne, Student, Clayton ; dépendance de queue
- **J48** Stationnarité — Racine unitaire, test ADF, différenciation
- **J49** Autocorrélation — ACF / PACF, Ljung-Box
- **J50** Modèles AR, MA, ARMA — Équations, identification, prévision
- **J51** Bruit blanc et marche aléatoire — Processus i.i.d., marche aléatoire, efficience faible
- **J52** Clustering de volatilité et ARCH — ε²_t, effets ARCH, test d'Engle
- **J53** GARCH(1,1) — σ²_t = ω + α·ε²_{t−1} + β·σ²_{t−1}, estimation MLE
- **J54** GARCH asymétriques — EGARCH, GJR, effet de levier
- **J55** Volatilité réalisée intraday — RV = Σ r²_intra, bruit de microstructure
- **J56** Monte Carlo : bases — Générateurs pseudo-aléatoires, erreur en 1/√N
- **J57** Simuler des variables aléatoires — Inversion de la CDF, Box-Muller, acceptation-rejet
- **J58** Optimisation numérique — Newton, gradient, contraintes (scipy)
- **J59** Chaînes de Markov en finance — Matrices de transition, notations de crédit, régimes

### Mois 3 — Taux & fixed income (Intermédiaire)

- **J60** Taux d'intérêt et conventions — Simple, composé, continu ; ACT/360, 30/360
- **J61** Pricing d'une obligation — P = Σ C/(1+y)^t + N/(1+y)^T, prix clean/dirty
- **J62** Rendement à maturité (YTM) — Solveur Newton-Raphson
- **J63** Duration — Macaulay, modifiée, D = −(1/P)·dP/dy
- **J64** Convexité — P ≈ P₀(1 − D·Δy + ½·C·Δy²)
- **J65** Courbe des taux : formes et interprétation — Pentification, inversion, théories (anticipations, prime de terme)
- **J66** DV01 et couverture obligataire — DV01, ratio de couverture
- **J67** Courbe zéro-coupon par bootstrapping — Facteurs d'actualisation, taux zéro
- **J68** Interpolation de courbe — Linéaire, splines cubiques, log-DF
- **J69** Nelson-Siegel-Svensson — Paramètres β0..β3, τ, calibration
- **J70** Taux forwards et FRA — f(t₁,t₂), pricing d'un FRA
- **J71** Swaps de taux : pricing — Taux par, valeur MtM
- **J72** Taux de référence : €STR, SOFR, EURIBOR — Réforme IBOR, taux overnight composés
- **J73** Multi-courbes et actualisation OIS — Post-2008, basis, CSA
- **J74** Risque de taux d'un swap — DV01, key rate durations
- **J75** Stratégies de courbe — Steepener, flattener, butterfly
- **J76** Caps, floors et swaptions — Black 76, Bachelier (normal)
- **J77** Modèle de Vasicek — dr = a(b − r)dt + σdW, formule ZC
- **J78** Modèle CIR — dr = a(b − r)dt + σ√r dW, condition de Feller
- **J79** Modèles de taux : panorama — Short rate vs modèles de marché (HJM, LMM)
- **J80** Hull-White et arbre trinomial — θ(t), ajustement à la courbe initiale
- **J81** Inflation — Obligations indexées, breakeven
- **J82** Risque de crédit — Spread, probabilité de défaut, recovery, survie e^{−λt}
- **J83** CDS — Jambe prime / protection, bootstrapping des hazard rates
- **J84** Obligations convertibles (intro) — Plancher obligataire, option de conversion
- **J85** Repo, financement et carry — Repo, haircut, carry & roll-down
- **J86** Notations et migration de crédit — Agences, matrices de migration
- **J87** Spreads souverains européens — Spreads vs Bund, risque de fragmentation
- **J88** Politique monétaire et courbe — QE, forward guidance, anticipations
- **J89** Asset swaps et z-spread — Spread d'asset swap, z-spread, comparaison au CDS
- **J90** Futures sur taux : Bund et CTD — Facteur de conversion, cheapest-to-deliver, basis trading

### Mois 4 — Calcul stochastique & pricing (Intermédiaire)

- **J91** De la marche aléatoire au brownien — Limite d'échelle, propriétés
- **J92** Propriétés du mouvement brownien — Variation quadratique, non-différentiabilité
- **J93** Intégrale d'Itô — Sommes de Riemann non anticipatives, isométrie
- **J94** Lemme d'Itô — df = f'dX + ½f''d⟨X⟩
- **J95** Mouvement brownien géométrique — dS = μS dt + σS dW, solution lognormale
- **J96** Schémas numériques d'EDS — Euler-Maruyama, Milstein, ordre de convergence
- **J97** Variation totale et quadratique — Pourquoi le calcul classique échoue
- **J98** Martingales et probabilité risque-neutre — Pas d'arbitrage ⇔ existence de Q
- **J99** Girsanov — Changement de mesure, dérive
- **J100** Modèle binomial CRR — u, d, p risque-neutre, n périodes
- **J101** Options américaines en binomial — Exercice anticipé, frontière d'exercice
- **J102** Dérivation de l'EDP de Black-Scholes — Portefeuille de réplication
- **J103** Formule de Black-Scholes — d₁, d₂, N(·), interprétation
- **J104** Black-Scholes : hypothèses et limites — Vol constante, continuité, frictions
- **J105** Feynman-Kac — Lien EDP ↔ espérance
- **J106** Différences finies explicites — Grille, stabilité (CFL)
- **J107** Implicite et Crank-Nicolson — Systèmes tridiagonaux, précision
- **J108** Monte Carlo pour options européennes — Estimateur, IC, convergence
- **J109** Réduction de variance — Antithétique, variables de contrôle, importance sampling
- **J110** Quasi-Monte Carlo — Suites de Sobol, discrépance
- **J111** Convergence et erreurs numériques — Biais, variance, ordre de convergence
- **J112** Longstaff-Schwartz — Régression pour la valeur de continuation
- **J113** Black 76 et dividendes discrets — Options sur futures, saut de dividende
- **J114** Jump-diffusion de Merton — Poisson + sauts lognormaux
- **J115** Processus de Poisson et de Lévy — Intensité, Variance Gamma
- **J116** Pricing par FFT (Carr-Madan) — Fonction caractéristique, amortissement
- **J117** Introduction à la calibration — Fonction objectif, optimiseurs, stabilité
- **J118** Options sur futures, FX et indices — Garman-Kohlhagen, Black 76, dividende continu
- **J119** Greeks par Malliavin (intro) — Poids de Malliavin, greeks de payoffs discontinus
- **J120** Changement de numéraire et option de Margrabe — Numéraire, échange de deux actifs

### Mois 5 — Greeks & hedging (Avancé)

- **J121** Delta — ∂V/∂S, interprétation probabiliste
- **J122** Gamma — ∂²V/∂S², convexité de la position
- **J123** Vega — ∂V/∂σ, profil selon strike et maturité
- **J124** Theta et relation theta-gamma — Θ + ½σ²S²Γ + rSΔ − rV = 0
- **J125** Rho et greeks d'ordre 2 — Vanna, volga, charm, speed
- **J126** Calcul des greeks — Différences finies, pathwise, AAD
- **J127** Greeks en fonction du temps et de la moneyness — Comportement près de l'échéance
- **J128** Delta hedging pas à pas — Réplication dynamique, autofinancement
- **J129** P&L du delta hedging — P&L ≈ ½ΓS²(σ²_réal − σ²_imp)dt
- **J130** Hedging discret — Erreur de couverture vs fréquence
- **J131** Hedging avec coûts — Modèle de Leland, bandes de non-transaction
- **J132** Gamma scalping — Long gamma, monétiser la vol réalisée
- **J133** Hedge à vol implicite vs réalisée — Choix de la vol de couverture
- **J134** Réplication statique — Payoffs construits à partir de calls et puts
- **J135** Greeks de portefeuille — Agrégation, risque par sous-jacent
- **J136** Neutralité gamma et vega — Couverture avec plusieurs options
- **J137** Pin risk et échéance — Gamma explosif près du strike
- **J138** Risk reversals et butterflies — Exposition skew et convexité
- **J139** Hedging des produits de bourse côté émetteur — Warrants/turbos : book émetteur, gap risk
- **J140** Scénarios de stress — Matrice spot × vol
- **J141** Value at Risk d'options — Delta-normal, delta-gamma, full revaluation
- **J142** P&L explain — Attribution delta, gamma, vega, theta, résiduel
- **J143** Sticky strike vs sticky delta — Dynamique du smile et delta
- **J144** Dividendes et repo — Impact sur forwards et greeks
- **J145** Hedging en présence de sauts — Limites du delta hedge
- **J146** Market making d'options — Edge, quote, inventaire de greeks
- **J147** Hedging croisé indice vs actions — Bêta-hedge, risque de base
- **J148** Hedging d'options américaines — Exercice anticipé et greeks
- **J149** Hedging du vega par la term structure — Vega pondéré √T, buckets de maturité
- **J150** Hedging avec futures et ETF — Risque de base, roll, coût de portage
- **J151** Vanna, volga et hedging de la vol de vol — Approche vanna-volga

### Mois 6 — Volatilité (Avancé)

- **J152** Volatilité implicite — Inversion de BS : Newton, Brent
- **J153** Smile et skew — Origines : sauts, levier, offre/demande
- **J154** Surface de vol à partir de données réelles — Nettoyage des quotes, moneyness
- **J155** Arbitrage sur la surface — Calendar spread, butterfly, densité positive
- **J156** Paramétrisation SVI — w(k) = a + b(ρ(k−m) + √((k−m)² + σ²))
- **J157** SSVI et interpolation en maturité — Surface sans arbitrage
- **J158** Densité risque-neutre — Breeden-Litzenberger, densité implicite
- **J159** Volatilité locale de Dupire — σ_loc(K,T) à partir des prix
- **J160** Simulation sous vol locale — MC avec σ(S,t)
- **J161** Modèle de Heston : intuition — Variance stochastique CIR, corrélation ρ
- **J162** Heston : pricing par Fourier — Fonction caractéristique
- **J163** Heston : calibration — Optimisation, stabilité des paramètres
- **J164** SABR — Formule de Hagan, β, ρ, ν
- **J165** Dynamique du smile — Comportement des modèles quand le spot bouge
- **J166** Variance swaps — Réplication par strip d'options (1/K²)
- **J167** Volatility swaps — Ajustement de convexité
- **J168** Calcul du VIX — Méthodologie CBOE
- **J169** Term structure de vol et futures VIX — Contango, roll yield
- **J170** Variance risk premium — Vol implicite − réalisée
- **J171** Corrélation implicite et dispersion — Vol d'indice vs constituants
- **J172** Vol réalisée : estimateurs — Parkinson, Garman-Klass, Yang-Zhang
- **J173** Trading de vol — Straddles delta-hedgés, timing
- **J174** Skew trading — Risk reversals, skew rich/cheap
- **J175** Rough volatility (intro) — Exposant de Hurst, fBm
- **J176** Prévision de vol par ML — HAR, features, gradient boosting
- **J177** Vol FX — Conventions en delta, ATM, RR, BF
- **J178** Cas : crash de mars 2020 — Déformation des surfaces
- **J179** Volatilité et corrélation en crise — Hausse des corrélations, vol de vol
- **J180** Dividendes implicites et dividend swaps — Dividendes implicites des options, futures sur dividendes
- **J181** Options sur VIX et vol de vol — Smile des options VIX, convexité

### Mois 7 — Exotiques & produits structurés (Avancé)

- **J182** Options digitales — Cash-or-nothing, asset-or-nothing, réplication par spread
- **J183** Options barrières : formules fermées — KO/KI, parité in-out
- **J184** Barrières en Monte Carlo — Biais de monitoring, correction de Broadie-Glasserman
- **J185** Options asiatiques — Moyenne arithmétique/géométrique, variable de contrôle
- **J186** Lookbacks — Max/min du chemin
- **J187** Compound et chooser — Options sur options
- **J188** Options parisiennes et barrières à fenêtre — Temps passé sous la barrière
- **J189** Options multi-actifs — Worst-of, best-of, corrélation
- **J190** Options quanto — Ajustement de dérive par corrélation FX
- **J191** Cliquets et forward start — Exposition à la vol forward
- **J192** Greeks des exotiques — Discontinuités, gamma de barrière
- **J193** Autocall : structure — Coupons, barrière de rappel, protection
- **J194** Autocall : pricing Monte Carlo — Probabilités de rappel, durée espérée
- **J195** Autocall : greeks et risques — Delta, vega, corrélation, dividendes
- **J196** Reverse convertible — Obligation + put vendu
- **J197** Produits à capital garanti — ZC + call, participation
- **J198** Marge émetteur et fair value — Prix de vente vs valeur théorique
- **J199** Risques d'un book de structurés — Corrélation, dividendes, vega, skew
- **J200** Turbos infinis et mini-futures — Niveau de financement, stop-loss
- **J201** Warrants : pricing et market making — Spread, quote presence, smile émetteur
- **J202** Market making de produits de bourse — Quote presence, spreads, couverture du flux
- **J203** Accumulateurs et TARF — Structures path-dependent à cible
- **J204** Exotiques à exercice américain — Bermudéennes, LSM
- **J205** Correlation trading — Corrélation implicite des worst-of
- **J206** Stochastic local vol (LSV) — Fonction de levier, calibration
- **J207** Model risk — Prix selon modèle : BS, LV, Heston
- **J208** Déconstruire un term sheet — Lecture et réplication
- **J209** Range accruals et produits à coupon conditionnel — Comptage de jours, digitales en série
- **J210** Réglementation — PRIIPs, KID, scénarios de performance
- **J211** Produits hybrides — Equity-taux, equity-crédit, corrélations croisées
- **J212** XVA sur produits structurés (intro) — CVA, FVA, impact sur le prix

### Mois 8 — Portefeuille & gestion des risques (Expert)

- **J213** Markowitz — min w'Σw sous contraintes
- **J214** Frontière efficiente — Actif sans risque, tangent portfolio
- **J215** CAPM et SML — E[R] = r_f + β(E[R_m] − r_f)
- **J216** APT et modèles factoriels — Exposition factorielle, risque spécifique
- **J217** Fama-French 3 et 5 facteurs — Régressions factorielles
- **J218** Construire des facteurs — Value, momentum, quality, low vol
- **J219** Facteurs de risque macro — Inflation, croissance, taux comme facteurs
- **J220** Black-Litterman — Équilibre + vues
- **J221** Risk parity — Contributions au risque égales
- **J222** Hierarchical Risk Parity — Clustering, bisection récursive
- **J223** Shrinkage de covariance — Ledoit-Wolf, bruit d'estimation
- **J224** Critère de Kelly — f* = μ/σ², croissance géométrique
- **J225** Rebalancement — Calendaire vs seuils, coûts
- **J226** Coûts de transaction et rotation du portefeuille — Turnover, optimisation avec coûts
- **J227** VaR — Historique, paramétrique, Monte Carlo
- **J228** Expected shortfall — ES/CVaR, cohérence
- **J229** Backtesting de VaR — Test de Kupiec, Christoffersen
- **J230** Stress tests — Scénarios historiques et hypothétiques
- **J231** Théorie des valeurs extrêmes — GPD, peaks over threshold
- **J232** Risque de liquidité — Coût de liquidation, LVaR
- **J233** Corrélation dynamique — DCC-GARCH, corrélation conditionnelle
- **J234** Mesures de performance — Sharpe, Sortino, Calmar, IR, omega
- **J235** Drawdowns — Max drawdown, durée, underwater
- **J236** Attribution de performance — Brinson : allocation, sélection
- **J237** Risk budgeting — Budgets de risque par stratégie
- **J238** Optimisation robuste — Incertitude sur les paramètres
- **J239** Levier et sizing — Vol targeting, levier optimal
- **J240** Allocation entre classes d'actifs — Actions, taux, alternatifs ; 60/40
- **J241** Risque de modèle et réserves — Model reserve, prudent valuation
- **J242** Crises de risque : LTCM, Archegos — Situations réelles (LTCM, Archegos)
- **J243** Risque d'un desk d'options — Limites de greeks, VaR d'options, stress

### Mois 9 — Stratégies systématiques & backtesting (Expert)

- **J244** Backtester vectorisé — Signal → positions → P&L
- **J245** Backtester événementiel — Événements, ordres, exécution
- **J246** Momentum time-series — Signal de tendance, vol scaling
- **J247** Momentum cross-sectional — Classement, long/short
- **J248** Mean reversion — Z-score, bandes
- **J249** Biais de backtest — Look-ahead, survivorship, data snooping
- **J250** Mesurer une stratégie — Hit ratio, payoff ratio, turnover, capacité
- **J251** Cointégration — Engle-Granger, Johansen
- **J252** Pairs trading — Sélection de paires, seuils
- **J253** Filtre de Kalman — Hedge ratio dynamique
- **J254** Ornstein-Uhlenbeck — Demi-vie, seuils optimaux
- **J255** Stat arb par ACP — Résidus factoriels, s-score
- **J256** Stratégies de carry — FX carry, carry de taux
- **J257** Arbitrage statistique sur ETF — ETF vs panier, spreads sectoriels
- **J258** Coûts de transaction réalistes — Spread, impact, capacité
- **J259** Overfitting — Deflated Sharpe, PBO
- **J260** Walk-forward et validation — Fenêtres glissantes, out-of-sample
- **J261** Combiner des signaux — Pondération, orthogonalisation
- **J262** Trend following multi-actifs — Approche CTA, risk parity
- **J263** Saisonnalité et anomalies — Effets calendaires
- **J264** Volatility targeting — Exposition inversement proportionnelle à la vol
- **J265** Stratégies options systématiques — Vente de puts, overwriting, collars
- **J266** Event-driven — Earnings, dividendes, rebalancement d'indices
- **J267** Crypto — Funding rates, basis, perpétuels
- **J268** Paper trading via API — Connexion broker, ordres
- **J269** Monitoring et logging — Alertes, métriques live
- **J270** Risk management d'une stratégie — Stops, limites, kill switch
- **J271** Corrélation entre stratégies — Diversification des signaux
- **J272** Volatilité systématique multi-actifs — Vente de vol diversifiée, sizing
- **J273** Allocation dynamique entre stratégies — Regime switching, momentum de stratégies

### Mois 10 — Microstructure & market making (Expert)

- **J274** Données de carnet d'ordres — Messages, niveaux, reconstruction
- **J275** Décomposition du spread — Coûts de traitement, d'inventaire, adverse selection
- **J276** Modèle de Kyle — Insider, market maker, λ de Kyle
- **J277** Glosten-Milgrom — Information asymétrique, bid/ask
- **J278** Order flow imbalance — OFI, pouvoir prédictif
- **J279** Impact de marché — Loi en racine carrée, impact transitoire
- **J280** Matching engine et priorités — Prix-temps, pro-rata, ordres cachés
- **J281** Processus de Hawkes — Auto-excitation des ordres
- **J282** Avellaneda-Stoikov — Prix de réservation, spread optimal
- **J283** Inventaire et skew des quotes — Gestion de l'inventaire
- **J284** Market making d'ETF — Arbitrage NAV, couverture panier
- **J285** Market making d'options — Surface de cotation, gestion des greeks
- **J286** Latence et HFT — Courses de latence, colocation
- **J287** Quoting multi-niveaux — Profondeur de cotation, taille des quotes
- **J288** Exécution optimale Almgren-Chriss — Trade-off impact/risque
- **J289** TWAP, VWAP, POV — Algorithmes d'exécution
- **J290** Transaction cost analysis — Implementation shortfall
- **J291** Smart order routing — Venues, fragmentation
- **J292** Adverse selection — Markouts, toxicité du flux
- **J293** Market making d'options binaires — Pricing, quotes, corrélations
- **J294** P&L d'un market maker — Spread capturé, adverse selection, inventaire
- **J295** Jeux de market making — Estimation, largeur de quote
- **J296** Modèles multi-agents — Agent-based market
- **J297** RL pour le market making — États, actions, récompense
- **J298** Relations lead-lag — Corrélations décalées, futures vs cash
- **J299** Fragmentation et réglementation — MiFID II, best execution
- **J300** Microstructure des produits de bourse — Quote presence, spreads, part de marché
- **J301** Microstructure des cryptos — Exchanges, funding, liquidité
- **J302** Market making sur futures et calendar spreads — Spreads calendaires, implied orders
- **J303** Crises de liquidité : flash crash 2010 — Flash crash 2010, épisodes de liquidité
- **J304** Microstructure des marchés d'options — Payment for order flow, pin, flux retail

### Mois 11 — Machine learning pour le trading (Quant trader)

- **J305** Pipeline ML pour la finance — Spécificités : non-stationnarité, faible signal
- **J306** Feature engineering — Features techniques, fractional differencing
- **J307** Labeling triple barrière — Take-profit, stop, horizon
- **J308** Validation croisée purgée — Purging, embargo
- **J309** Régression régularisée — Ridge, Lasso, Elastic Net
- **J310** Arbres et random forests — Bagging, profondeur
- **J311** Métriques de classification en finance — Précision, rappel, AUC, P&L
- **J312** Gradient boosting — XGBoost/LightGBM, hyperparamètres
- **J313** Importance des features et SHAP — MDI, MDA, SHAP
- **J314** Meta-labeling — Filtrer un signal primaire
- **J315** Clustering de régimes — K-means, GMM
- **J316** Hidden Markov Models — États cachés, Viterbi
- **J317** Réseaux de neurones — MLP, backprop, PyTorch
- **J318** Détection de ruptures — CUSUM, change point detection
- **J319** LSTM et séries temporelles — Mémoire, séquences
- **J320** Transformers pour séries temporelles — Attention
- **J321** NLP et sentiment — Embeddings, sentiment de news
- **J322** LLM pour la recherche quant — Extraction d'information, agents
- **J323** Données alternatives — Sources, biais, coûts
- **J324** Deep hedging — Hedging appris par réseau
- **J325** Embeddings et représentations — Word embeddings, similarité
- **J326** Reinforcement learning : bases — MDP, Q-learning
- **J327** RL pour le trading — Environnement de trading
- **J328** Méthodes bayésiennes — Prior, posterior, PyMC
- **J329** Processus gaussiens — Noyaux, incertitude
- **J330** ML pour la calibration — Réseau qui apprend la calibration
- **J331** ML pour la surface de vol — Interpolation par réseau
- **J332** Interprétabilité des modèles — PDP, ICE, limites
- **J333** Pièges du ML en finance — Fuites, overfitting, régimes
- **J334** ML pour l'exécution optimale — RL appliqué à l'exécution

### Mois 12 — Quant trading avancé (Quant trader)

- **J335** Arbitrage de volatilité — Vol implicite vs prévision, sizing, hedging
- **J336** Sizing d'une stratégie de vol — Vega notional, limites, Kelly appliqué
- **J337** Dispersion trading avancé — Vol d'indice vs constituants, sélection, hedging
- **J338** Swaps de corrélation — Réplication, pricing, risque
- **J339** Trading de skew et de convexité — Risk reversals, butterflies, skew forward
- **J340** Trading de la term structure de vol — Calendar spreads, vol forward
- **J341** Volatilité autour des earnings — Saut implicite, straddles d'earnings
- **J342** Options sur ETF à levier — Rebalancement quotidien, decay, vol
- **J343** Vol de vol et options sur variance — Options sur variance réalisée
- **J344** Arbitrage d'indice — Fair value du future, panier
- **J345** Arbitrage de dividendes — Futures sur dividendes, risque de dividendes
- **J346** Basis trading actions — Repo implicite, futures vs cash
- **J347** Delta one : total return swaps — TRS, financement, synthétique
- **J348** Arbitrage d'ETF avancé — Panier de création, couverture, coûts
- **J349** Convertible arbitrage — Long convertible, short action, greeks
- **J350** Financement et repo actions — Prêt-emprunt de titres, coût de portage
- **J351** Relations cross-asset — Taux, actions, vol, FX : corrélations de régime
- **J352** Options FX : stratégies et market making — Smile en delta, RR/BF, barrières FX
- **J353** Options sur matières premières — Saisonnalité, options sur futures, spreads
- **J354** Options crypto — Smile, vol, funding, plateformes
- **J355** Tail hedging et stratégies convexes — Coût de portage, efficacité
- **J356** Primes de risque alternatives — Carry, value, momentum, vol cross-asset
- **J357** Corrélation cross-asset en trading — Hedges macro, couvertures croisées
- **J358** Gérer un book en stress : 2008, 2020, 2022 — Liquidité, gap risk, corrélations
- **J359** Market making d'options avancé — Surfaces de cotation, inventaire de greeks, adverse selection
- **J360** Flux et positionnement des dealers — Gamma exposure (GEX), pinning
- **J361** Allocation du capital entre stratégies — Budgets de risque, performance ajustée
- **J362** Infrastructure d'un desk quant — Données, latence, monitoring, contrôle des risques
- **J363** Le métier de quant trader de A à Z — Synthèse : pricing, risque, stratégies, exécution
- **J364** Construire et défendre une idée de trade — Thèse, pricing, risque, sortie
- **J365** Notebook 365 : carte de tous les concepts — Liens entre les 365 sujets, suite du parcours
