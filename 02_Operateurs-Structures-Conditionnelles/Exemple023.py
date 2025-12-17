def trouver_multiples():
    
    nombre = int(input("Entrez un nombre : "))
    
    seuil = int(input("Entrez le seuil maximum pour les multiples (ex. 100) : "))

    print(f"Les multiples de {nombre} jusqu'à {seuil} sont :")
    for i in range(1, seuil + 1):  
        multiple = nombre * i
        if multiple > seuil:
            break  
        print(multiple, end=" ")  

    print()  


trouver_multiples()
