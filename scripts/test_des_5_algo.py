import matplotlib.pyplot as plt

# tester les 5 algorithmes
algorithmes = {
    'SVD': SVD(random_state=42),
    'KNN': KNNBasic(sim_options={'user_based': True}),
    'NMF': NMF(random_state=42),
    'BaselineOnly': BaselineOnly(),
    'SlopeOne': SlopeOne()
}

resultats = {}

for nom, modele in algorithmes.items():
    print(f"entrainement de {nom}...")
    modele.fit(train)
    predictions = modele.test(test)
    rmse = accuracy.rmse(predictions, verbose=False)
    resultats[nom] = round(rmse, 4)
    print(f"{nom} RMSE : {resultats[nom]}")

print("\n--- Résultats finaux ---")
for nom, rmse in sorted(resultats.items(), key=lambda x: x[1]):
    print(f"{nom} : {rmse}")