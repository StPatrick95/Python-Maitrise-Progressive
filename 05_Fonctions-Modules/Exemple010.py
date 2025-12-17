def calcul_imc(poids, taille):
    if isinstance(poids, (int, float)) and isinstance(taille, (int, float)):
        return poids / (taille ** 2)
    else:
        print("Les valeurs doivent être numériques")