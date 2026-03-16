# Pokemon ML Project

Analyse et classification des Pokémon par leurs stats avec Pandas, 
Matplotlib et Scikit-learn.

## Résultats
| Modèle        | Accuracy |
|---------------|----------|
| Random Forest | 95.62%   |
| KNN           | 92.50%   |
| Decision Tree | 96.25%   |

## Installation

### Avec Docker (recommandé)
```bash
# Cloner le projet
git clone https://github.com/Fl0wzed/pokemon_data.git
cd pokemon_data

# Lancer l'analyse
docker compose run --rm analyse

# Lancer le ML
docker compose run --rm ml
```

### Sans Docker
```bash
pip install -r requirements.txt
python data_analyse.py
python machine_learning.py
```

### Stack technique
- Python 3.14.2
- Pandas, Matplotlib
- Scikit-learn