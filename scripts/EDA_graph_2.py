# graph 2 produits par categorie

plt.figure(figsize=(10, 5))
cats = donnees['product_category'].value_counts()
cats.plot(kind='bar', color='coral')
plt.title('Produits par categorie')
plt.xlabel('categorie')
plt.ylabel('nombre')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()