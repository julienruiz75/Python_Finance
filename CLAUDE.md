# Projet Python_Finance — Finance de marché & Python

Un notebook Jupyter par jour, poussé sur `github.com/julienruiz75/Python_Finance`.
Auteur : stagiaire en salle de marché **equity derivatives** qui veut progresser en finance de marché et en Python.
Le programme complet est dans `README.md` (section « Programme ») : c'est la source de vérité pour savoir quel sujet traiter chaque jour.

## Commande quotidienne

« Jour X : fais le notebook du jour, exécute-le, et push. »
→ Prendre le sujet du jour X dans le programme du README, produire le notebook, l'exécuter, mettre à jour le README (cocher le jour), commit et push.

## Format des notebooks

- **Nom de fichier** : `XXX_nom_de_la_notion.ipynb` à la racine (numéro sur 3 chiffres, snake_case, sans accents). Exemple : `001_librairies_python_finance.ipynb`.
- **Langue** : tout en français ; maths en LaTeX avec `$...$` et `$$...$$` (rendu correct sur GitHub) (texte, commentaires, titres de graphiques, noms d'axes). Les noms de variables Python peuvent rester en anglais.
- **Structure type** (s'inspirer du jour 1, `001_librairies_python_finance.ipynb`) :
  1. Titre `# Jour X — Titre`, sous-titre, et une **question de marché** qui motive la notion.
  2. Installation (`%pip install -q ...`) puis imports et configuration graphique.
  3. Paramètres de l'étude regroupés en haut (ticker, dates, etc.).
  4. Théorie avec les **maths en LaTeX** (définitions, dérivations utiles, hypothèses).
  5. Code Python **commenté**, fonctions typées quand c'est utile.
  6. **Graphiques** matplotlib (plotly si l'interactivité apporte quelque chose), titres et axes lisibles.
  7. **Backtest** quand la notion s'y prête, sans biais d'anticipation (signaux décalés avec `shift(1)`), avec coûts de transaction et comparaison à un benchmark.
  8. Interprétation des résultats, avec un regard « desk » : comment ça s'utilise en salle de marché.
  9. Vérifications (`assert`) sur les relations clés quand c’est utile.
  10. **Conclusion** « À retenir » (tableau récapitulatif + points clés). **Pas d’exercices.**
- **Données** : réelles via `yfinance` quand c'est possible (cache dans `.cache/yfinance`, gérer l'échec du téléchargement proprement). Données simulées si aucune source gratuite n'existe (par exemple pour les surfaces de volatilité), en le disant explicitement.
- Le notebook doit tourner de bout en bout sur un kernel propre.

## Vérification avant commit

- Exécuter le notebook entièrement : `jupyter nbconvert --to notebook --execute --inplace day_XXX_....ipynb`.
- Aucune erreur ; garder les sorties (graphiques visibles sur GitHub).
- Si un téléchargement échoue de façon transitoire, réessayer avant de modifier le code.

## Git

- **Règle n°1 : ne jamais mentionner Claude ni une IA**, ni dans les commits (pas de ligne `Co-Authored-By`), ni dans les PR, ni dans le README, ni dans les notebooks.
- Branche `main`, remote `origin`.
- Un commit par jour, message en français : `Jour X : <titre de la notion>`.
- Ne pas committer `.cache/`, les checkpoints ni les données téléchargées.
- Push sur `origin main` après vérification.

## Environnement

- Python 3.13, dépendances dans `requirements.txt` (pandas, numpy, scipy, matplotlib, plotly, yfinance, statsmodels, jupyter).
- Ajouter une dépendance à `requirements.txt` dès qu'un notebook en a besoin.
