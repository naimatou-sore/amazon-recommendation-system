
import pickle
import pandas as pd
import time

# charger le modele SVD
def charger_modele(chemin="modele_svd.pkl"):
    with open(chemin, "rb") as f:
        modele = pickle.load(f)
    return modele

# generer les recommandations pour un utilisateur
def generer_recommandations(userId, modele, donnees, n=5, categorie="Toutes", prix_max=3000):
    
    # tous les produits disponibles
    tous_produits = donnees["productId"].unique()
    
    # produits deja notes par cet utilisateur
    deja_notes = donnees[donnees["userId"] == userId]["productId"].tolist()
    
    # produits pas encore notes
    pas_encore = [p for p in tous_produits if p not in deja_notes]
    
    # calculer le temps de prediction
    debut = time.time()
    
    # predire les notes avec SVD
    predictions = [modele.predict(userId, p) for p in pas_encore]
    
    temps = round(time.time() - debut, 2)
    
    # trier par score decroissant
    predictions.sort(key=lambda x: x.est, reverse=True)
    
    # filtrer et construire les resultats
    resultats = []
    for pred in predictions:
        info = donnees[donnees["productId"] == pred.iid].iloc[0]
        
        # filtre categorie
        if categorie != "Toutes" and info["product_category"] != categorie:
            continue
        
        # filtre prix
        if info["discounted_price"] > prix_max:
            continue
        
        resultats.append({
            "product_title": info["product_title"],
            "product_category": info["product_category"],
            "discounted_price": info["discounted_price"],
            "original_price": info["original_price"],
            "product_rating": info["product_rating"],
            "score_svd": round(pred.est, 2),
            "productId": pred.iid,
        })
        
        if len(resultats) == n:
            break
    
    return resultats, temps

# historique des notes de l utilisateur
def get_historique(userId, donnees):
    user_data = donnees[donnees["userId"] == userId].copy()
    historique = user_data[["product_title", "product_category", "Rating"]].copy()
    historique.columns = ["Produit", "Categorie", "Note"]
    historique = historique.sort_values("Note", ascending=False)
    return historique

# profil utilisateur
def get_profil(userId, donnees):
    user_data = donnees[donnees["userId"] == userId]
    nb_notes = len(user_data)
    cat_pref = user_data["product_category"].value_counts().index[0] if nb_notes > 0 else "N/A"
    note_moy = round(user_data["Rating"].mean(), 1) if nb_notes > 0 else 0
    return nb_notes, cat_pref, note_moy
