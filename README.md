# python-exercices

Exercices du module **Python pour l'analyse de données** (HETIC).

## Installation

```bash
git clone <url-du-depot>
cd python-exercices
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Exercices

| Dossier | Sujet | Lancer |
|---|---|---|
| exercice-01 | Variables et calculs | `python exercice-01/exercice.py` |
| exercice-02 | Classer avec des conditions | `python exercice-02/exercice.py` |
| exercice-03 | Une semaine de températures (listes, boucles) | `python exercice-03/exercice.py` |
| exercice-04 | Chiffre d'affaires d'un café (dictionnaires) | `python exercice-04/exercice.py` |
| exercice-05 | Module de notes (fonctions, import, try/except) | `cd exercice-05 && python main.py` |
| exercice-06 | Premier contact avec le Titanic (pandas) | ouvrir `exercice-06/exercice.ipynb` |
| exercice-07 | Interroger les passagers (filtres, tris) | `exercice-07/exercice.ipynb` |
| exercice-08 | Nettoyer et justifier (manquants, doublons, types, aberrants) | `exercice-08/exercice.ipynb` |
| exercice-09 | Répondre à des questions (groupby, pivot_table, crosstab) | `exercice-09/exercice.ipynb` |
| exercice-10 | Enrichir par une jointure (merge) | `exercice-10/exercice.ipynb` |
| exercice-11 | Un mois de taxis à New York (séries temporelles) | `exercice-11/exercice.ipynb` |
| exercice-12 | Cinq graphiques, cinq réponses (Matplotlib, Seaborn) | `exercice-12/exercice.ipynb` |

**Ordre :** l'exercice 08 crée `data/titanic_propre.csv`, utilisé par les exercices 09, 10 et 12. Lancer le 08 en premier.
Dans VS Code, choisir le kernel `.venv` en haut à droite de chaque notebook.

## Mini projet

[`projet/`](projet/) : analyse des homicides aux États-Unis (1980-2014), jeu de données Kaggle. Voir [projet/README.md](projet/README.md).
