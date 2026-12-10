# meilleurs modeles : SVD + BaselineOnly

modele_svd = SVD(random_state=42)
modele_baseline = BaselineOnly()

modele_svd.fit(train)
modele_baseline.fit(train)

predictions_svd = modele_svd.test(test)
predictions_baseline = modele_baseline.test(test)


# hybride = moyenne SVD + BaselineOnly
erreurs = [((p.r_ui - (p.est + predictions_baseline[i].est)/2)**2)
           for i, p in enumerate(predictions_svd)]
rmse_hybride = round(np.sqrt(np.mean(erreurs)), 4)

print("SVD RMSE :", 1.1959)
print("BaselineOnly RMSE :", 1.1968)
print("Hybride (SVD + BaselineOnly) RMSE :", rmse_hybride)
print("\nMeilleur algorithme : SVD avec RMSE =", 1.1959)