# Travailler à deux

## Une tâche, une branche

`main` doit toujours fonctionner. Chaque tâche passe par une branche courte et une pull request
relue par l'autre membre du binôme.

```bash
git switch main
git pull
git switch -c feat/eda
# ... travail et commits ...
git push -u origin feat/eda
```

- Branches : `feat/…`, `fix/…` ou `docs/…`.
- Commits : préfixe conventionnel en anglais, description en français.
  Exemple : `feat(eda): ajoute la distribution des montants`.
- Code, noms de variables et commentaires en anglais. Documentation et rapport en français.

## Notebooks

Deux personnes ne modifient pas le même notebook en même temps : les conflits y sont pénibles à
résoudre.

| Notebook | Étapes du sujet | Responsable |
| --- | --- | --- |
| `01_eda.ipynb` | 2 et 4 : présentation des données, analyse exploratoire | à définir |
| `02_preprocessing.ipynb` | 3 et 5 : prétraitement, variables | à définir |
| `03_modeling.ipynb` | 6 : KNN, arbre de décision, Random Forest, AdaBoost, régression logistique | à définir |
| `04_evaluation.ipynb` | 7 et 8 : comparaison, erreurs, interprétation | à définir |

Les étapes 1 (compréhension) et 9 (conclusion) sont rédigées dans le rapport. Si les modèles sont
répartis entre les deux membres, créer un notebook par modèle (`03_modeling_knn.ipynb`).

Les sorties des notebooks sont effacées au commit. Enregistrer les figures à garder dans
`reports/figures/`. Le code utilisé par plusieurs notebooks va dans `src/credit_fraud/`.

## À décider ensemble avant la modélisation

Pour que les modèles soient comparables, ces choix doivent être communs et codés une seule fois
dans `src/credit_fraud/` :

- le traitement des doublons, avant la séparation des données ;
- la séparation train / validation / test, avec `RANDOM_STATE` ;
- la métrique principale : avec très peu de fraudes, l'accuracy seule est trompeuse ;
- la gestion du déséquilibre (pondération, SMOTE, sous-échantillonnage), appliquée uniquement aux
  données d'entraînement, à l'intérieur de la validation croisée.

## Dépendances et vérifications

`uv add <paquet>` ajoute une dépendance : committer `pyproject.toml` et `uv.lock` ensemble.
Après un `git pull` qui modifie `uv.lock`, relancer `uv sync`.

Les contrôles se lancent à chaque commit. Pour les lancer à la main :

```bash
uv run pre-commit run --all-files
```

Si un contrôle corrige un fichier, refaire `git add` puis `git commit`.
