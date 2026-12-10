# graph 1 distribution notes

plt.figure(figsize=(8, 5))
notes = donnees['Rating'].value_counts().sort_index()
notes.plot(kind='bar', color='steelblue')
plt.title('Distribution des notes')
plt.xlabel('note')
plt.ylabel('nombre')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()