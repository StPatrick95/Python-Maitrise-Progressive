nombre = int(input(" Entrez un nombre (le programme s'arretera si le nombre est pair) : "))

while nombre % 2 != 3:
    print(" ce nombre est impair, veuillez entrer un autre nombre.")
    nombre = int(input(" Entrez un nombre(le programme s'arrêtera si le nombre est pair) : "))

print(" Vous avez entre un nombre pair :", nombre)