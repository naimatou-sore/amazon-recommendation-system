# graph 4 note moyenne par categorie

plt.figure(figsize=(12, 5))
moy_cat = donnees.groupby('product_category')['Rating'].mean().sort_values()
moy_cat.plot(kind='bar', color='red')
plt.title('note moyenne par categorie')
plt.xlabel('categorie')
plt.ylabel('note moyenne')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()