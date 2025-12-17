def calculer_rectangle():
    
    longueur = float(input("Entrez la longueur du rectangle : "))
    largeur = float(input("Entrez la largeur du rectangle : "))

    
    perimetre = 2 * (longueur + largeur)

    
    aire = longueur * largeur

    
    print(f"Le périmètre du rectangle est de {perimetre:.2f} unités.")
    print(f"L'aire du rectangle est de {aire:.2f} unités carrées.")

calculer_rectangle()
