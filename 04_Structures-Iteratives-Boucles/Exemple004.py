liste = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
nombre = int(input(" Veuillez saisir un nombre !: "))

for index,liste in enumerate(liste):
    print(f"{index} x {nombre}")