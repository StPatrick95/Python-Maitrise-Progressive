def caisse_enregistreuse():
    total = 0.0
    article = 1  

    print("Entrez le prix de chaque article (0 pour terminer) :")

    while True:
        prix = float(input(f"Prix de l'article {article} (ou 0 pour terminer) : "))
        
        if prix == 0:
            break
        
        total += prix
        article += 1

    print(f"Le total des achats est de {total:.2f} $.")

caisse_enregistreuse()
