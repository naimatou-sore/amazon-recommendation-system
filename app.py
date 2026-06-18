
import streamlit as st
import pandas as pd
import pickle
from surprise import SVD, KNNBasic

# charger les donnees et modeles
donnees = pd.read_csv('data_clean_final.csv', sep=';')

with open('modele_svd.pkl', 'rb') as f:
    modele_svd = pickle.load(f)

with open('modele_knn.pkl', 'rb') as f:
    modele_knn = pickle.load(f)

# titre de l application
st.title("Systeme de recommandation Amazon Electronics")
st.write("Entrez un identifiant utilisateur pour obtenir des recommandations personnalisees")

# liste des utilisateurs disponibles
utilisateurs = donnees['userId'].unique().tolist()
userId = st.selectbox("Choisir un utilisateur", utilisateurs)

# choix du modele
modele_choisi = st.radio("Choisir le modele", ["SVD", "KNN", "Hybride"])

if st.button("Recommander"):
    tous_produits = donnees['productId'].unique()
    deja_notes = donnees[donnees['userId'] == userId]['productId'].tolist()
    pas_encore = [p for p in tous_produits if p not in deja_notes]
    
    if modele_choisi == "SVD":
        preds = [modele_svd.predict(userId, p) for p in pas_encore]
    elif modele_choisi == "KNN":
        preds = [modele_knn.predict(userId, p) for p in pas_encore]
    else:
        preds_svd = [modele_svd.predict(userId, p) for p in pas_encore]
        preds_knn = [modele_knn.predict(userId, p) for p in pas_encore]
        preds = preds_svd
        for i in range(len(preds)):
            preds[i] = preds[i]._replace(est=(preds_svd[i].est + preds_knn[i].est) / 2)
    
    preds.sort(key=lambda x: x.est, reverse=True)
    top5 = preds[:5]
    
    st.subheader(f"Top 5 recommandations ({modele_choisi})")
    for i, pred in enumerate(top5, 1):
        info = donnees[donnees['productId'] == pred.iid].iloc[0]
        st.write(f"**{i}. {info['product_title']}**")
        st.write(f"Categorie : {info['product_category']} | Prix : {info['discounted_price']}$ | Note predite : {round(pred.est, 2)}/5")
        st.divider()
