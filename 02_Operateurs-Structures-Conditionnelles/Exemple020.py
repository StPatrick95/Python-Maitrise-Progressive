def compter_voyelles(mot):
    
    voyelles = "aeiouAEIOU"
    
    compte = sum(1 for char in mot if char in voyelles)
    
    return compte

mot = input("Entrez un mot : ")


nombre_voyelles = compter_voyelles(mot)

print(f"Le nombre de voyelles dans '{mot}' est : {nombre_voyelles}")
