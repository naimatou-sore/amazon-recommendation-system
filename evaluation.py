
import numpy as np
from surprise import accuracy
from surprise import Dataset, Reader, SVD, KNNBasic, NMF, BaselineOnly, SlopeOne
from surprise.model_selection import train_test_split
import time

# resultats deja calcules dans le projet
def get_resultats_modeles():
    resultats = {
        "SVD": 1.1959,
        "BaselineOnly": 1.1968,
        "KNN": 1.2084,
        "SlopeOne": 1.2804,
        "NMF": 1.3360,
    }
    return resultats

# calculer MAE sur les predictions SVD
def calculer_mae(predictions):
    erreurs = [abs(pred.r_ui - pred.est) for pred in predictions]
    return round(np.mean(erreurs), 4)

# calculer RMSE et MAE du modele SVD
def evaluer_modele(donnees):
    lecteur = Reader(rating_scale=(1, 5))
    data = Dataset.load_from_df(
        donnees[["userId", "productId", "Rating"]], lecteur)
    train, test = train_test_split(data, test_size=0.2, random_state=42)
    
    debut = time.time()
    modele = SVD(random_state=42)
    modele.fit(train)
    temps_entrainement = round(time.time() - debut, 2)
    
    predictions = modele.test(test)
    
    rmse = round(accuracy.rmse(predictions, verbose=False), 4)
    mae = calculer_mae(predictions)
    
    return rmse, mae, temps_entrainement
