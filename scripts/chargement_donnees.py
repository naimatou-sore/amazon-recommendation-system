!pip install scikit-surprise -q

import pandas as pd
import numpy as np
from surprise import Dataset, Reader, SVD, KNNBasic, NMF, BaselineOnly, SlopeOne, accuracy
from surprise.model_selection import train_test_split

# charger les donnees
donnees = pd.read_csv('data_final.csv', sep=';')

# remplir les valeurs manquantes
donnees['product_rating'] = donnees['product_rating'].fillna(donnees['product_rating'].median())
donnees['discounted_price'] = donnees['discounted_price'].fillna(donnees['discounted_price'].median())
donnees['original_price'] = donnees['original_price'].fillna(donnees['original_price'].median())
donnees['product_category'] = donnees['product_category'].fillna('Other Electronics')

# preparer pour surprise
lecteur = Reader(rating_scale=(1, 5))
donnees_surprise = Dataset.load_from_df(donnees[['userId', 'productId', 'Rating']], lecteur)
train, test = train_test_split(donnees_surprise, test_size=0.2, random_state=42)

print("donnees chargees :", donnees.shape)
print("tout est pret !")