def trouver_plus_grand_nombre():

    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))
    nombre3 = float(input("Entrez le troisième nombre : "))

    plus_grand = max(nombre1, nombre2, nombre3)

    print(f"Le plus grand nombre parmi {nombre1}, {nombre2} et {nombre3} est {plus_grand}.")

trouver_plus_grand_nombre()
