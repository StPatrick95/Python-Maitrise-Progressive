liste = [10, 20, 30, 40, 50]
nombre = int(input(" Veuillez saisir un nombre!: "))

for liste in liste:
    if nombre == liste:
        print(f" le nombre ce trouve dans la liste: ",  liste)
    else: 
        print(f" ce nombre s'y trouve pas: ", liste)