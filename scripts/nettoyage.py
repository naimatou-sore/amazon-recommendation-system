<!-- nettoyage -->

# remplacer les valeurs manquantes par la médiane
donnees['product_rating'] = donnees['product_rating'].fillna(
    donnees['product_rating'].median())
donnees['discounted_price'] = donnees['discounted_price'].fillna(
    donnees['discounted_price'].median())
donnees['original_price'] = donnees['original_price'].fillna(
    donnees['original_price'].median())

# pour la catégorie on met "Other Electronics"
donnees['product_category'] = donnees['product_category'].fillna('Other Electronics')

print("taille du dataset :", donnees.shape)       # (10000, 9)
print("valeurs manquantes :", donnees.isnull().sum())  # 0 partout