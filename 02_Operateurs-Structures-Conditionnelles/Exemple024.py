def gerer_inventaire():
    
    stock_initial = int(input("Entrez le stock initial du produit : "))

    
    articles_vendus = int(input("Combien d'articles ont été vendus ? : "))

    
    stock_restant = stock_initial - articles_vendus

    
    if stock_restant >= 0:
        print(f"Le stock restant est de {stock_restant} unité(s).")
    else:
        print("Erreur : Le nombre d'articles vendus dépasse le stock initial.")


gerer_inventaire()
