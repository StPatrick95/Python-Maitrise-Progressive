while True:
    nombre = int(input(" Veuillez saisir un nombre : "))
    if nombre % 2 != 0:
        print(" Le nombre est impair. Veuillez saisir un autre nombre. ")
        continue
    else:
        print(" Le nombre est pair. Fin du programme.")
        break