import matplotlib.pyplot as plt

noms = list(resultats.keys())
rmses = list(resultats.values())
couleurs = ['#2196F3' if r == min(rmses) else '#90CAF9' for r in rmses]

plt.figure(figsize=(10, 5))
bars = plt.bar(noms, rmses, color=couleurs)
plt.title('Comparaison des RMSE des 5 algorithmes')
plt.xlabel('Algorithme')
plt.ylabel('RMSE')
plt.ylim(1.1, 1.4)

for bar, rmse in zip(bars, rmses):
    plt.text(bar.get_x() + bar.get_width()/2, 
             bar.get_height() + 0.005, 
             str(rmse), ha='center', fontweight='bold')

plt.tight_layout()
plt.show()