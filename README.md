# credit_fraud

Détection des transactions bancaires frauduleuses. Projet en binôme du cours
« Algorithme pour l'apprentissage », Master Science des données, IDMC 2026-2027.

- Sujet : [docs/](docs/)
- Jeu de données : [Credit Card Fraud Detection (Kaggle)](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- Travailler à deux : [CONTRIBUTING.md](CONTRIBUTING.md)

## Échéances

| Date | Livrable |
| --- | --- |
| 13 janvier 2027 | Envoi de la présentation |
| 14 janvier 2027 | Rapport écrit (une vingtaine de pages maximum) et soutenance de 15 min |

## Installation

Prérequis : Git et [uv](https://docs.astral.sh/uv/getting-started/installation/).
uv installe la bonne version de Python si elle manque.

```bash
git clone git@github.com:vraiSlophil/credit_fraud.git
cd credit_fraud
uv sync
uv run pre-commit install
```

Télécharger ensuite le jeu de données sur Kaggle et placer `creditcard.csv` dans `data/raw/`.
Le fichier (151 Mo) dépasse la limite de GitHub : il n'est pas versionné.

Pour vérifier l'installation (résultat attendu : `(284807, 31)`) :

```bash
uv run python -c "from credit_fraud.data import load_raw_data; print(load_raw_data().shape)"
```

Pour ouvrir les notebooks :

```bash
uv run jupyter lab
```

## Organisation

```text
data/raw/           données d'origine, jamais modifiées (non versionnées)
data/processed/     données préparées (non versionnées)
docs/               sujet
notebooks/          analyses, un notebook par étape
reports/figures/    figures du rapport et de la présentation
src/credit_fraud/   code commun aux notebooks
```
