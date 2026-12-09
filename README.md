# Système de recommandation de produits électroniques Amazon

Projet de fin d'année (1re année du cycle ingénieur en informatique, ISMAGI Rabat, 2025-2026).

Application web qui recommande des produits électroniques à un utilisateur à partir de ses notes passées, grâce au **filtrage collaboratif**.

## Objectif
Comparer plusieurs algorithmes de recommandation, retenir le plus performant et le rendre utilisable dans une application interactive.

## Données
- Deux jeux de données publics de **Kaggle** : [notations Amazon Electronics](https://www.kaggle.com/datasets/saurav9786/amazon-product-reviews) et [produits Amazon](https://www.kaggle.com/datasets/karkavelrajaj/amazon-sales-dataset).
- Dataset final de **10 000 lignes et 9 colonnes** (`data_final.csv`).
- Nettoyage : utilisateurs ayant noté au moins 5 produits, valeurs manquantes remplacées par la médiane.

## Méthode
Cinq algorithmes de **Scikit-Surprise**, évalués avec le RMSE (80 % entraînement / 20 % test) :

| Algorithme | RMSE |
|---|---|
| **SVD** | **1,1959** |
| BaselineOnly | 1,1968 |
| KNN | 1,2084 |
| SlopeOne | 1,2804 |
| NMF | 1,3360 |

Le **SVD** est retenu et sauvegardé au format pickle (`modele_svd.pkl`).

## Application Streamlit
- **Accueil** : indicateurs clés et principe du système
- **Recommandations** : recommandations personnalisées, filtrées par catégorie et par prix maximum
- **Détail produit**, **Dashboard** (6 graphiques d'analyse exploratoire), **Performance** (comparaison des modèles) et **Panier**

## Technologies
Python, Pandas, NumPy, Scikit-Surprise, Matplotlib, Streamlit, Google Colab

## Lancer le projet
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Limites
- Les informations produit ont été associées aux notes de façon **aléatoire**, faute d'identifiant commun entre les deux sources : les recommandations sont donc une démonstration technique, pas des suggestions réalistes.
- Le démarrage à froid (nouvel utilisateur) n'est pas traité.
- L'évaluation repose uniquement sur le RMSE.

## Auteure
Naimatou SORE — [LinkedIn](https://www.linkedin.com/in/naimatou-sore)
