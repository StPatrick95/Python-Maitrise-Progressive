mot = input(" Entrez un mot: ")
try:
    nombre = int(input(" Entrez un nombre : "))
except ValueError:
    print(" Veuillez entrer un nombre valide.")
    exit()

if nombre < 0:
    print("Le nombre doit être positif.")
else:
    compteur = 0
    while compteur < nombre:
        print(mot)
        compteur += 1