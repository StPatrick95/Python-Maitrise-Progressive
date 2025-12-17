nombre = int(input(" Entrez un nombre pour commencer le compte à rebours : "))

while nombre < 0:
    print(" veuillez entrer un nombre positif.")
    nombre = int(input("Entrez un nombre pour commencer le compte à rebours: "))

while nombre >= 0:
    nombre -=1
print(" compte à rebours terminé !")