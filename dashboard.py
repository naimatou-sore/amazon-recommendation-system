
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import numpy as np

def afficher_dashboard(donnees):

    st.markdown("## Tableau de bord - Analyse des donnees")
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Distribution des notes")
        fig, ax = plt.subplots(figsize=(6, 4))
        notes = donnees["Rating"].value_counts().sort_index()
        bars = ax.bar(notes.index, notes.values, color="#FF9900", edgecolor="white", linewidth=0.5)
        ax.set_xlabel("Note", fontsize=11)
        ax.set_ylabel("Nombre", fontsize=11)
        ax.set_title("Distribution des notes utilisateurs", fontsize=12, fontweight="bold")
        ax.set_facecolor("#F9F9F9")
        fig.patch.set_facecolor("#FFFFFF")
        for bar, val in zip(bars, notes.values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
                   str(val), ha="center", fontsize=9, fontweight="bold")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col2:
        st.markdown("### Repartition des categories (%)")
        fig, ax = plt.subplots(figsize=(8, 6))
        cats = donnees["product_category"].value_counts()
        couleurs = plt.cm.Set3(np.linspace(0, 1, len(cats)))
        def format_pct(pct):
            return f"{pct:.1f}" if pct >= 2 else ""

        wedges, texts, autotexts = ax.pie(
            cats.values,
            labels=None,
            autopct=format_pct,
            colors=couleurs,
            startangle=90,
            pctdistance=0.8
        )
        for autotext in autotexts:
            autotext.set_fontsize(8)
            autotext.set_fontweight("bold")
        total = cats.values.sum()
        labels_legende = [f"{nom} ({val/total*100:.1f}%)" for nom, val in zip(cats.index, cats.values)]

        ax.legend(
            wedges,
            labels_legende,
            title="Categories",
            loc="upper left",
            bbox_to_anchor=(-0.3, 1.1),
            fontsize=8,
            title_fontsize=9
        )
        ax.set_title("Repartition par categorie", fontsize=12, fontweight="bold", pad=20)
        fig.patch.set_facecolor("#FFFFFF")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.markdown("---")
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("### Top 10 categories les plus notees")
        fig, ax = plt.subplots(figsize=(6, 4))
        top_cats = donnees["product_category"].value_counts().head(10)
        ax.barh(top_cats.index[::-1], top_cats.values[::-1], color="#232F3E")
        ax.set_xlabel("Nombre de notes", fontsize=11)
        ax.set_title("Top 10 categories", fontsize=12, fontweight="bold")
        ax.set_facecolor("#F9F9F9")
        fig.patch.set_facecolor("#FFFFFF")
        for i, val in enumerate(top_cats.values[::-1]):
            ax.text(val + 5, i, str(val), va="center", fontsize=9)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col4:
        st.markdown("### Distribution des prix")
        fig, ax = plt.subplots(figsize=(6, 4))
        prix = donnees["discounted_price"].dropna()
        prix = prix[prix < prix.quantile(0.95)]
        ax.hist(prix, bins=30, color="#00A650", edgecolor="white", linewidth=0.5)
        ax.set_xlabel("Prix ($)", fontsize=11)
        ax.set_ylabel("Nombre de produits", fontsize=11)
        ax.set_title("Distribution des prix", fontsize=12, fontweight="bold")
        ax.set_facecolor("#F9F9F9")
        fig.patch.set_facecolor("#FFFFFF")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    st.markdown("---")
    col5, col6 = st.columns(2)

    with col5:
        st.markdown("### Note moyenne par categorie")
        fig, ax = plt.subplots(figsize=(6, 4))
        moy_cat = donnees.groupby("product_category")["Rating"].mean().sort_values()
        ax.bar(range(len(moy_cat)), moy_cat.values, color="red", edgecolor="white")
        ax.set_xticks(range(len(moy_cat)))
        ax.set_xticklabels(moy_cat.index, rotation=45, ha="right", fontsize=7)
        ax.set_ylabel("Note moyenne", fontsize=11)
        ax.set_title("Note moyenne par categorie", fontsize=12, fontweight="bold")
        ax.set_ylim(3.5, 5.0)
        ax.set_facecolor("#F9F9F9")
        fig.patch.set_facecolor("#FFFFFF")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col6:
        st.markdown("### Evaluations par categorie")
        fig, ax = plt.subplots(figsize=(6, 4))
        eval_cat = donnees["product_category"].value_counts()
        ax.bar(range(len(eval_cat)), eval_cat.values, color="purple", edgecolor="white")
        ax.set_xticks(range(len(eval_cat)))
        ax.set_xticklabels(eval_cat.index, rotation=45, ha="right", fontsize=7)
        ax.set_ylabel("Nombre d'evaluations", fontsize=11)
        ax.set_title("Evaluations par categorie", fontsize=12, fontweight="bold")
        ax.set_facecolor("#F9F9F9")
        fig.patch.set_facecolor("#FFFFFF")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
