import random

nombre_mystere = random.randint(1, 100)
devinette = 0

print(" Bienvenue au jeu du nombre mystère !")
print(" Je pense à un nombre entre 1 et 100. Essayez de le deviner !")

while devinette != nombre_mystere :
    devinette = int(input(" Entrez votre devinette : "))

    if devinette < nombre_mystere:
        print(" Plus grand !")
    elif devinette > nombre_mystere:
        print(" Plus petit !")
    else:
        print(" Félicitation ! Vous avez deviné le nombre mystere :", nombre_mystere)