somme = 0

nombre = float(input(" Entrez un nombrre (0 pour arrêter): "))
while nombre != 0:
    somme += nombre
    nombre = float(input(" Entrez un autre (0 pour arrêter) : "))
print(" La somme total des nombrres entrés est :", somme)