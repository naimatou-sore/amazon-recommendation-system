
import streamlit as st
import pandas as pd
import pickle
from recommendation import charger_modele, generer_recommandations, get_historique, get_profil
from dashboard import afficher_dashboard
from evaluation import get_resultats_modeles
from utils import get_image, calcul_remise, get_badge, get_badge_color, get_icone
import matplotlib.pyplot as plt
import numpy as np
import os

# configuration page
st.set_page_config(
    page_title="Amazon Electronics - Système de Recommandation",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# mémoire de session : conserve les résultats affichés et la fiche produit consultée
if "reco_resultats" not in st.session_state:
    st.session_state.reco_resultats = None
if "reco_temps" not in st.session_state:
    st.session_state.reco_temps = None
if "produit_detail" not in st.session_state:
    st.session_state.produit_detail = None
if "panier" not in st.session_state:
    st.session_state.panier = []
if "vue_panier" not in st.session_state:
    st.session_state.vue_panier = False
if "onglet_actif" not in st.session_state:
    st.session_state.onglet_actif = 0

# style css
st.markdown("""
<style>
.stApp { background-color: #EAEDED; }
header[data-testid="stHeader"] { display: none; }
.block-container { padding: 1rem 2rem !important; }

.st-key-navbar_box {
    background-color: #131921;
    padding: 12px 24px 8px 24px;
    border-radius: 8px;
    margin-bottom: 16px;
}
.logo { color: #FF9900; font-size: 1.8em; font-weight: 900; }
.logo span { color: white; font-size: 0.45em; vertical-align: super; }
.logo-wrap { position: relative; height: 40px; }

.navbar-separator { border-top: 1px solid #2a3444; margin: 8px 0 4px 0; }

.st-key-navbar_top div[data-testid="stHorizontalBlock"] {
    align-items: center;
    gap: 0;
}
.st-key-navbar_top div[data-testid="stButton"] > button {
    background: transparent;
    border: none;
    color: #FF9900;
    font-size: 1.1em;
    font-weight: bold;
    box-shadow: none;
    padding: 4px 8px;
    margin: 0;
}
.st-key-navbar_top div[data-testid="stHorizontalBlock"] > div:last-child div[data-testid="stButton"] {
    display: flex;
    justify-content: flex-end;
}
.st-key-navbar_top div[data-testid="stHorizontalBlock"] > div:last-child div[data-testid="stButton"] > button:hover {
    color: #fff;
    background: rgba(255,153,0,0.15);
}

/* bouton du logo : invisible, superpose exactement sur le texte "amazon.fr" existant */
.st-key-logo_click_wrap { position: relative; display: inline-block; }
.st-key-logo_click_wrap div[data-testid="stButton"] {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
}
.st-key-logo_click_wrap div[data-testid="stButton"] > button {
    width: 100%;
    height: 100%;
    background: transparent;
    border: none;
    box-shadow: none;
    opacity: 0;
    cursor: pointer;
    padding: 0;
    margin: 0;
}

.st-key-navbar_tabs div[data-testid="stHorizontalBlock"] { gap: 4px; }
.st-key-navbar_tabs div[data-testid="stButton"] > button {
    background: transparent;
    border: none;
    border-bottom: 3px solid transparent;
    border-radius: 0;
    color: #CCC;
    font-weight: 500;
    box-shadow: none;
    padding-bottom: 8px;
    white-space: nowrap;
}
.st-key-navbar_tabs div[data-testid="stButton"] > button:hover {
    color: #FF9900;
    background: transparent;
}
.tab-actif button {
    color: #FF9900 !important;
    font-weight: bold !important;
    border-bottom: 3px solid #FF9900 !important;
}

.metric-card {
    background: white;
    border-radius: 8px;
    padding: 16px;
    text-align: center;
    border: 1px solid #DDD;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}
.metric-value { font-size: 2em; font-weight: bold; color: #FF9900; }
.metric-label { font-size: 0.85em; color: #666; margin-top: 4px; }

.product-card {
    background: white;
    border-radius: 10px;
    padding: 0;
    margin-bottom: 16px;
    border: 1px solid #DDD;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    overflow: hidden;
    transition: box-shadow 0.2s;
}
.product-card:hover { box-shadow: 0 6px 16px rgba(0,0,0,0.15); }

.product-header {
    background: #131921;
    padding: 8px 16px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.product-rank {
    background: #FF9900;
    color: #111;
    font-weight: bold;
    font-size: 1em;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
}
.product-body { padding: 16px; display: flex; gap: 16px; }
.product-img { width: 120px; height: 100px; object-fit: cover; border-radius: 6px; flex-shrink: 0; }
.product-info { flex: 1; }
.product-title { color: #0066C0; font-weight: bold; font-size: 0.95em; margin: 0 0 6px 0; line-height: 1.4; }
.product-title a { color: #0066C0; text-decoration: none; }
.product-title a:hover { text-decoration: underline; }
.product-cat { color: #888; font-size: 0.8em; margin: 0 0 6px 0; }
.product-price { font-size: 1.3em; font-weight: bold; color: #B12704; margin: 0; }
.product-old { color: #888; font-size: 0.8em; text-decoration: line-through; margin-left: 6px; }
.product-remise { color: white; background: #CC0C39; font-size: 0.75em; padding: 2px 6px; border-radius: 3px; margin-left: 6px; font-weight: bold; }
.stars { color: #FF9900; font-size: 0.9em; }
.progress-bar-bg { background: #EEE; border-radius: 10px; height: 8px; margin: 6px 0; }
.progress-bar-fill { border-radius: 10px; height: 8px; }
.prime { color: #00A8E0; font-size: 0.8em; font-weight: bold; }
.add-cart {
    background: #FF9900;
    color: #111;
    border: none;
    border-radius: 20px;
    padding: 6px 16px;
    font-size: 0.8em;
    font-weight: bold;
    cursor: pointer;
    margin-top: 8px;
    display: inline-block;
}

.sidebar-section {
    background: white;
    border-radius: 8px;
    padding: 14px;
    margin-bottom: 12px;
    border: 1px solid #DDD;
}
.sidebar-title {
    font-size: 0.95em;
    font-weight: bold;
    color: #232F3E;
    border-bottom: 2px solid #FF9900;
    padding-bottom: 6px;
    margin-bottom: 10px;
}

.footer {
    background: #232F3E;
    color: #CCC;
    text-align: center;
    padding: 20px;
    border-radius: 8px;
    margin-top: 30px;
    font-size: 0.85em;
}
</style>
""", unsafe_allow_html=True)

# CHARGEMENT DONNÉES
@st.cache_data
def charger_donnees():
    df = pd.read_csv("data_final.csv", sep=";")
    df["product_rating"] = pd.to_numeric(df["product_rating"], errors="coerce").fillna(df["product_rating"].median())
    df["discounted_price"] = pd.to_numeric(df["discounted_price"], errors="coerce").fillna(df["discounted_price"].median())
    df["original_price"] = pd.to_numeric(df["original_price"], errors="coerce").fillna(df["original_price"].median())
    df["product_category"] = df["product_category"].fillna("Other Electronics")
    return df

@st.cache_resource
def charger_svd():
    return charger_modele("modele_svd.pkl")

donnees = charger_donnees()
svd = charger_svd()

# NAVBAR
nb_panier = len(st.session_state.panier)
label_panier = f" 🛒 Panier ({nb_panier})" if nb_panier > 0 else " 🛒 Panier"

with st.container(key="navbar_box"):
    with st.container(key="navbar_top"):
        col_logo, col_sous, col_panier = st.columns([1, 3, 1])
        with col_logo:
            with st.container(key="logo_click_wrap"):
                st.markdown('<div class="logo-wrap"><span class="logo">amazon<span>.fr</span></span></div>', unsafe_allow_html=True)
                if st.button("", key="btn_logo_accueil"):
                    st.session_state.onglet_actif = 0
                    st.session_state.vue_panier = False
                    st.rerun()
        with col_sous:
            st.markdown(
                '<div style="color:#CCC; font-size:0.85em; text-align:center; margin-top:8px;">'
                'Système de Recommandation - Machine Learning</div>',
                unsafe_allow_html=True
            )
        with col_panier:
            if st.button(label_panier, key="btn_panier_navbar", use_container_width=True):
                st.session_state.vue_panier = True
                st.rerun()

    st.markdown('<div class="navbar-separator"></div>', unsafe_allow_html=True)

    with st.container(key="navbar_tabs"):
        noms_onglets = [" Accueil", " Recommandations", " Dashboard", " Performance", " À propos"]
        cols_tabs = st.columns(len(noms_onglets))
        for idx_tab, col_tab in enumerate(cols_tabs):
            with col_tab:
                if idx_tab == st.session_state.onglet_actif:
                    st.markdown('<div class="tab-actif">', unsafe_allow_html=True)
                clique = st.button(noms_onglets[idx_tab], key=f"tab_btn_{idx_tab}", use_container_width=True)
                if idx_tab == st.session_state.onglet_actif:
                    st.markdown('</div>', unsafe_allow_html=True)
                if clique:
                    st.session_state.onglet_actif = idx_tab
                    st.session_state.vue_panier = False
                    st.rerun()

if st.session_state.vue_panier:
    if st.button(" ← Retour"):
        st.session_state.vue_panier = False
        st.rerun()

    st.markdown("##  Mon Panier")
    st.markdown("---")

    if not st.session_state.panier:
        st.info("Votre panier est vide.")
    else:
        total = 0
        for j, item in enumerate(st.session_state.panier):
            col_a, col_b = st.columns([4, 1])
            with col_a:
                st.markdown(f"**{item['nom']}**")
                st.markdown(f"{item['categorie']} —  ${item['prix']} — Score SVD : {item['score']}/5")
            with col_b:
                if st.button(" Supprimer", key=f"suppr_panier_{j}"):
                    st.session_state.panier.pop(j)
                    st.rerun()
            total += float(item["prix"])
            st.markdown("---")
        st.markdown(f"###  Total : ${round(total, 2)}")

    st.stop()


# ONGLET 1  ACCUEIL
if st.session_state.onglet_actif == 0:
    st.markdown("##  Amazon Electronics - Système de Recommandation")
    st.markdown("*Recommandations personnalisées basées sur l'algorithme SVD*")
    st.markdown("---")

    # metriques principales
    nb_users = donnees["userId"].nunique()
    nb_produits = donnees["productId"].nunique()
    nb_notes = len(donnees)
    nb_cats = donnees["product_category"].nunique()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{nb_users:,}</div>
            <div class="metric-label">👤 Utilisateurs</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{nb_produits:,}</div>
            <div class="metric-label">📦 Produits</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{nb_notes:,}</div>
            <div class="metric-label">⭐ Évaluations</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{nb_cats}</div>
            <div class="metric-label">📂 Catégories</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("###  Comment fonctionne le système ?")
        st.markdown("""
        Notre système utilise l'algorithme **SVD (Singular Value Decomposition)**,
        une technique de factorisation matricielle qui analyse les habitudes de notation
        de milliers d'utilisateurs pour prédire les produits qu'un utilisateur est
        susceptible d'apprécier.

        **Étapes du processus :**
        1.  Chargement de votre historique d'achats
        2.  Identification des produits non encore notés
        3.  Prédiction des notes par SVD
        4.  Tri et affichage des meilleures recommandations
        """)

    with col_b:
        st.markdown("###  Performance du modèle")
        st.markdown("""
        Le modèle SVD a été sélectionné après comparaison de **5 algorithmes** :
        """)
        resultats = get_resultats_modeles()
        for nom, rmse in sorted(resultats.items(), key=lambda x: x[1]):
            emoji = "▪️ " if nom == "SVD" else "▪️"
            st.markdown(f"{emoji} **{nom}** - RMSE : {rmse}")
        st.success(" SVD est le meilleur algorithme avec RMSE = 1.1959")


# ONGLET 2 RECOMMANDATIONS

if st.session_state.onglet_actif == 1:
    col_side, col_main = st.columns([1, 3])

    with col_side:
        st.markdown("### ⚙️ Paramètres")

        utilisateurs = donnees["userId"].unique().tolist()
        userId = st.selectbox(" Choisir un utilisateur", utilisateurs)

        nb_reco = st.slider(" Nombre de recommandations", 5, 20, 5)

        categories = ["Toutes"] + sorted(donnees["product_category"].unique().tolist())
        categorie = st.selectbox(" Filtrer par catégorie", categories)

        prix_max = st.slider(" Prix maximum ($)", 0, 3000, 3000, 50)

        st.markdown("---")

        nb_notes_user, cat_pref, note_moy = get_profil(userId, donnees)
        st.markdown("### 👤 Profil utilisateur")
        st.markdown(f" Produits notés : **{nb_notes_user}**")
        st.markdown(f" Catégorie favorite : **{cat_pref}**")
        st.markdown(f" Note moyenne : **{note_moy}/5**")

        st.markdown("---")
        btn_reco = st.button(" Générer les recommandations",
                             use_container_width=True, type="primary")
        btn_reset = st.button(" Reset", use_container_width=True)

        if btn_reset:
            st.rerun()

    with col_main:
        # historique utilisateur
        with st.expander(" Voir mon historique d'achats", expanded=False):
            historique = get_historique(userId, donnees)
            st.dataframe(historique, use_container_width=True, height=200)

        st.markdown("---")

        if btn_reco:
            with st.spinner(" Analyse de vos préférences en cours..."):
                resultats, temps = generer_recommandations(
                    userId, svd, donnees, nb_reco, categorie, prix_max)

            st.session_state.reco_resultats = resultats
            st.session_state.reco_temps = temps
            st.session_state.produit_detail = None

        if st.session_state.produit_detail is not None:
            # ---------- VUE DETAIL PRODUIT ----------
            prod = st.session_state.produit_detail

            if st.button(" ← Retour aux recommandations"):
                st.session_state.produit_detail = None
                st.rerun()

            img_path = get_image(prod["product_category"])
            col_img, col_info = st.columns([1, 1.4])
            with col_img:
                if os.path.exists(img_path):
                    st.image(img_path, use_container_width=True)
                else:
                    st.markdown(
                        f'<div style="width:100%;height:280px;background:#EEE;border-radius:10px;'
                        f'display:flex;align-items:center;justify-content:center;font-size:5em;">'
                        f'{get_icone(prod["product_category"])}</div>',
                        unsafe_allow_html=True
                    )
            with col_info:
                st.markdown(f"##  {prod['product_title']}")
                st.markdown(f"**Catégorie :** {get_icone(prod['product_category'])} {prod['product_category']}")
                st.markdown(f"**Prix :** ${prod['discounted_price']}  ~~${prod['original_price']}~~")
                st.markdown(f"**Note Amazon :** {'⭐' * round(prod['product_rating'])} {prod['product_rating']}/5")
                st.markdown(f"**Score SVD :** {prod['score_svd']}/5")
                st.markdown(f"[ Voir ce produit sur Amazon](https://www.amazon.com/dp/{prod['productId']})")

        elif st.session_state.reco_resultats is not None:
            # ---------- VUE LISTE DES RECOMMANDATIONS ----------
            resultats = st.session_state.reco_resultats
            temps = st.session_state.reco_temps

            if not resultats:
                st.warning(" Aucun produit trouvé avec ces filtres.")
            else:
                st.success(f" {len(resultats)} recommandations générées en {temps}s")

                # bouton telecharger CSV
                df_export = pd.DataFrame(resultats)
                csv = df_export.to_csv(index=False, sep=";")
                st.download_button(
                    " Télécharger les recommandations (CSV)",
                    data=csv,
                    file_name=f"recommandations_{userId[:8]}.csv",
                    mime="text/csv"
                )

                st.markdown(f"###  Top {len(resultats)} recommandations pour vous")

                for i, prod in enumerate(resultats, 1):
                    remise = calcul_remise(prod["original_price"], prod["discounted_price"])
                    badge = get_badge(prod["score_svd"])
                    badge_color = get_badge_color(prod["score_svd"])
                    icone = get_icone(prod["product_category"])
                    img_path = get_image(prod["product_category"])
                    score_pct = round((prod["score_svd"] / 5) * 100)

                    remise_html = ""
                    if remise > 0:
                        remise_html = f'<span class="product-remise"> -{remise}%</span>'

                    # affichage image
                    img_html = ""
                    if os.path.exists(img_path):
                        import base64
                        with open(img_path, "rb") as img_f:
                            img_b64 = base64.b64encode(img_f.read()).decode()
                        img_html = f'<img src="data:image/jpeg;base64,{img_b64}" class="product-img">'
                    else:
                        img_html = f'<div style="width:120px;height:100px;background:#EEE;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:2em;flex-shrink:0;">{icone}</div>'

                    titre = str(prod["product_title"])
                    titre_court = titre[:90] + "..." if len(titre) > 90 else titre

                    html_carte = (
                        '<div class="product-card">'
                        '<div class="product-header">'
                        f'<div class="product-rank">{i}</div>'
                        f'<span style="color:#FF9900; font-weight:bold; font-size:0.85em;">{badge}</span>'
                        '</div>'
                        '<div class="product-body">'
                        f'{img_html}'
                        '<div class="product-info">'
                        f'<p class="product-title"><a href="https://www.amazon.com/dp/{prod["productId"]}" target="_blank" rel="noopener noreferrer">{titre_court}</a></p>'
                        f'<p class="product-cat">{icone} {prod["product_category"]}</p>'
                        f'<div class="stars">{"⭐" * round(prod["product_rating"])} {prod["product_rating"]}/5 (Amazon)</div>'
                        f'<p class="product-price">${prod["discounted_price"]} '
                        f'<span class="product-old">${prod["original_price"]}</span> {remise_html}</p>'
                        '<div style="margin-top:8px;">'
                        f'<span style="font-size:0.8em; color:#555;">Score SVD : <b>{prod["score_svd"]}/5</b></span>'
                        '<div class="progress-bar-bg">'
                        f'<div class="progress-bar-fill" style="width:{score_pct}%; background:{badge_color};"></div>'
                        '</div>'
                        '</div>'
                        '<span class="prime">✓ Livraison GRATUITE</span>'
                        '</div>'
                        '</div>'
                        '</div>'
                    )
                    st.markdown(html_carte, unsafe_allow_html=True)
                    if st.button(" 🔍 Voir ce produit en détail", key=f"detail_{i}", use_container_width=True):
                        st.session_state.produit_detail = prod
                        st.rerun()
                    if st.button(" 🛒 Ajouter au panier", key=f"panier_{i}", use_container_width=True):
                        st.session_state.panier.append({
                            "nom": prod["product_title"],
                            "categorie": prod["product_category"],
                            "prix": prod["discounted_price"],
                            "score": prod["score_svd"]
                        })
                        st.success(f"Ajouté au panier : {prod['product_title'][:40]}...")
        else:
            st.markdown("""
            <div style="background:white;border-radius:10px;padding:60px;text-align:center;border:1px solid #DDD;">
                <p style="font-size:3em;">🛒</p>
                <h3 style="color:#232F3E;">Prêt à découvrir vos recommandations ?</h3>
                <p style="color:#888;">Configurez vos paramètres et cliquez sur<br>
                <b>Générer les recommandations</b></p>
            </div>
            """, unsafe_allow_html=True)


# ONGLET 3  DASHBOARD

if st.session_state.onglet_actif == 2:
    afficher_dashboard(donnees)


# ONGLET 4  PERFORMANCE

if st.session_state.onglet_actif == 3:
    st.markdown("##  Performance du modèle SVD")
    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(" Modèle", "SVD")
    with col2:
        st.metric(" RMSE", "1.1959", delta="-0.0125 vs KNN")
    with col3:
        st.metric(" MAE", "~0.89")
    with col4:
        st.metric(" Temps moyen", "< 1s")

    st.markdown("---")
    st.markdown("###  Comparaison des 5 algorithmes testés")

    resultats = get_resultats_modeles()
    noms = list(resultats.keys())
    rmses = list(resultats.values())
    couleurs = ["#FF9900" if n == "SVD" else "#90CAF9" for n in noms]

    fig, ax = plt.subplots(figsize=(10, 4))
    bars = ax.bar(noms, rmses, color=couleurs, edgecolor="white", linewidth=0.5)
    ax.set_ylabel("RMSE", fontsize=12)
    ax.set_title("Comparaison RMSE — 5 algorithmes testés", fontsize=13, fontweight="bold")
    ax.set_ylim(1.1, 1.4)
    ax.set_facecolor("#F9F9F9")
    fig.patch.set_facecolor("#FFFFFF")
    for bar, rmse in zip(bars, rmses):
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.003,
                str(rmse), ha="center", fontsize=10, fontweight="bold")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

    st.success(" SVD est le meilleur modèle avec RMSE = 1.1959")


# ONGLET 5 — À PROPOS

if st.session_state.onglet_actif == 4:
    st.markdown("##  À propos du projet")
    st.markdown("---")

    with st.expander(" Le problème", expanded=True):
        st.markdown("""
        Amazon propose des millions de produits électroniques.
        Les utilisateurs sont submergés par le choix et ne trouvent pas facilement
        ce qui leur correspond. Un système de recommandation intelligent permet de
        filtrer automatiquement et de suggérer uniquement les produits adaptés
        aux préférences de chaque utilisateur.
        """)

    with st.expander(" Le dataset", expanded=False):
        st.markdown("""
        **Source :** Deux fichiers issus de Kaggle (McAuley Lab, UCSD)

        **Taille :** 10 000 lignes — 9 colonnes

        | Colonne | Description |
        |---|---|
        | userId | Identifiant unique de l'utilisateur |
        | productId | Identifiant unique du produit |
        | Rating | Note donnée (1 à 5) |
        | timestamp | Date de la note |
        | product_title | Nom du produit |
        | product_rating | Note moyenne Amazon |
        | discounted_price | Prix remisé ($) |
        | original_price | Prix original ($) |
        | product_category | Catégorie du produit |
        """)

    with st.expander(" L'algorithme SVD", expanded=False):
        st.markdown("""
        **SVD (Singular Value Decomposition)** est une technique de factorisation
        matricielle appliquée au filtrage collaboratif.

        **Principe :**
        - Chaque utilisateur et chaque produit sont représentés par un vecteur de facteurs latents
        - La note prédite est le produit scalaire de ces vecteurs
        - SVD minimise l'erreur entre notes réelles et prédites via la descente de gradient

        **Pourquoi SVD ?**
        Après avoir testé 5 algorithmes (SVD, KNN, NMF, BaselineOnly, SlopeOne),
        SVD s'est révélé le plus performant avec un RMSE de **1.1959**.
        """)

    with st.expander(" Informations sur le projet", expanded=False):
        st.markdown("""
        | | |
        |---|---|
        | **Étudiante** | Naimatou SORE |
        | **Encadrant** | M. Kamal NAJEM |
        | **Filière** | 1ère année Cycle Ingénieur — Génie Informatique |
        | **École** | ISMAGI |
        | **Année** | 2025 – 2026 |
        """)

# FOOTER
st.markdown("""
<div class="footer">
    <p>© 2026 Amazon Electronics Recommendation System - PFE iSMAGi</p>
    <p>Développé par <b>Naimatou SORE</b> | Encadrant : <b>M. Kamal NAJEM</b></p>
    <p>Algorithme : SVD | RMSE : 1.1959 | Python · Streamlit · Scikit-Surprise</p>
</div>
""", unsafe_allow_html=True)
