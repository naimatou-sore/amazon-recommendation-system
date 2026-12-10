# graph 3 les utilisateurs les plus actifs

plt.figure(figsize=(10, 5))
top_users = donnees['userId'].value_counts().head(10)
top_users.plot(kind='bar', color='green')
plt.title('top 10 utilisateurs actifs')
plt.xlabel('utilisateur')
plt.ylabel('nombre de notes')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()