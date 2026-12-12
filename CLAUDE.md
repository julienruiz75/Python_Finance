# Projet Python_Finance — Apprendre la finance de marché avec Python

Un notebook Jupyter par jour, poussé sur `github.com/julienruiz75/Python_Finance`.
Auteur : stagiaire en salle de marché **equity derivatives**.

**But du projet :** apprendre la **finance de marché**, du niveau débutant au niveau expert, **en utilisant Python**. Chaque jour est une **notion de finance** (de plus en plus avancée). Python et ses librairies s'apprennent **en traitant la notion**, au moment où le problème financier en a besoin. Ce n'est pas un cours de Python illustré par des exemples financiers.

Le programme complet (365 jours) est dans `PLAN.md` : c'est la source de vérité pour savoir quel sujet traiter chaque jour. Le `README.md` en donne le résumé et la liste des notebooks publiés. Chaque ligne donne la notion de finance, puis (en italique) l'outil Python du jour.

## Commande quotidienne

« Jour X : fais le notebook du jour, exécute-le, et push. »
→ Prendre le sujet du jour X dans `PLAN.md`, produire le notebook, l'exécuter, vérifier le rendu, cocher le jour dans `PLAN.md` avec le lien vers le notebook, l'ajouter à la liste « Notebooks publiés » du README, commit et push.

## Niveau d'explication

- **Tout part de zéro** au début du programme ; le niveau monte au fil des jours, mais chaque notion nouvelle reste expliquée complètement.
- **Chaque terme de marché est défini** la première fois qu'il apparaît (bid/ask, coupon, notionnel, moneyness…), idéalement dans un encadré « Vocabulaire du jour ».
- **Les maths sont détaillées pas à pas** : définition, formule décortiquée terme par terme, dérivation, exemple chiffré, puis vérification numérique dans le code.
- **L'outil Python du jour** (syntaxe, librairie, fonction) est présenté au moment où il sert, avec ce qu'il fait et pourquoi on l'utilise.
- **Code commenté ligne par ligne** (`#` sur presque chaque ligne).

## Format des notebooks

- **Nom de fichier** : `XXX_nom_de_la_notion.ipynb` à la racine (numéro sur 3 chiffres, snake_case, sans accents, nommé d'après la **notion de finance**). Exemple : `001_marches_financiers_classes_actifs.ipynb`.
- **Langue** : tout en français (texte, commentaires, titres de graphiques, noms d'axes) ; maths en LaTeX avec `$...$` et `$$...$$`. Les noms de variables Python peuvent rester en anglais.
- **Structure type** (s'inspirer des jours 1 à 3 : environ 20 à 25 cellules, 3 ou 4 graphiques, une seule notion) :
  1. Titre `# Jour X — <notion de finance>`, sous-titre indiquant l'outil Python du jour, et une **question de marché** qui motive la notion.
  2. Vocabulaire du jour : les termes de marché définis.
  3. Installation (`%pip install -q ...`) puis imports (chaque import commenté) et configuration graphique.
  4. Paramètres de l'étude regroupés en haut (tickers, dates, etc.).
  5. Théorie avec les **maths en LaTeX**, détaillées de zéro.
  6. Code Python **commenté**, fonctions typées quand c'est utile, outil Python expliqué quand il apparaît.
  7. **Graphiques** matplotlib soignés (plotly si l'interactivité apporte quelque chose) : titres, sous-titres, étiquettes directes, palette du projet.
  8. **Backtest** quand la notion s'y prête, sans biais d'anticipation (signaux décalés avec `shift(1)`), avec coûts de transaction et comparaison à un benchmark.
  9. Interprétation des résultats, avec un regard « desk » : comment ça s'utilise en salle de marché.
  10. **La finance en vrai** : un épisode de marché réel **directement lié à la notion du jour** (par exemple, pour la volatilité : le Volmageddon de février 2018), raconté comme un mécanisme : le contexte, ce qui s'est passé étape par étape, pourquoi la notion du jour l'explique, les conséquences et ce que les desks ont changé ensuite. Avec des chiffres datés, et si possible illustré par les données ou le code du notebook. Pas d'anecdote ni de liste de faits sans lien avec la notion.
  11. Vérifications (`assert`) sur les relations clés.
  12. **Conclusion** « À retenir » (tableaux récapitulatifs + points clés), puis l'annonce du jour suivant. **Pas d'exercices.**
- **Données** : réelles via `yfinance` quand c'est possible (cache dans `.cache/`, gérer l'échec du téléchargement proprement). Données simulées si aucune source gratuite n'existe (par exemple pour les surfaces de volatilité), en le disant explicitement.
- Le notebook doit tourner de bout en bout sur un kernel propre.

## Vérification avant commit

- Exécuter le notebook entièrement : `jupyter nbconvert --to notebook --execute --inplace XXX_....ipynb`.
- Aucune erreur ; garder les sorties (graphiques visibles sur GitHub).
- Regarder chaque graphique (chevauchements, étiquettes, cohérence avec le texte).
- Vérifier le rendu des formules : écrire `\$` pour un symbole dollar dans le texte, pas de `|` dans un code inline à l'intérieur d'un tableau, pas de `\&` dans une formule.
- Les chiffres cités dans le texte doivent correspondre aux sorties du notebook.
- Si un téléchargement échoue de façon transitoire, réessayer avant de modifier le code.

## Git

- **Règle n°1 : ne jamais mentionner Claude ni une IA**, ni dans les commits (pas de ligne `Co-Authored-By`), ni dans les PR, ni dans le README, ni dans les notebooks.
- Branche `main`, remote `origin`.
- Plusieurs commits par jour, poussés au fur et à mesure (environ toutes les 2 cellules du notebook) : la notebook est construite progressivement, chaque commit ajoute un bloc de cellules exécutées, message en français : `Jour X : <bloc ajouté>` (par exemple `Jour 6 : vocabulaire du jour`). Le dernier commit coche le jour dans `PLAN.md` et l'ajoute au README.
- Ne pas committer `.cache/`, les checkpoints ni les données téléchargées.
- Push sur `origin main` après vérification.

## Environnement

- Python 3.13, dépendances dans `requirements.txt`.
- Ajouter une dépendance à `requirements.txt` dès qu'un notebook en a besoin.
