def calculatrice():
    
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))

    operation = input("Choisissez l'opération (+, -, *, /) : ")

    if operation == '+':
        resultat = nombre1 + nombre2
        operation_texte = "addition"
    elif operation == '-':
        resultat = nombre1 - nombre2
        operation_texte = "soustraction"
    elif operation == '*':
        resultat = nombre1 * nombre2
        operation_texte = "multiplication"
    elif operation == '/':
        if nombre2 != 0:
            resultat = nombre1 / nombre2
            operation_texte = "division"
        else:
            print("Erreur : Division par zéro n'est pas possible.")
            return
    else:
        print("Opération non valide.")
        return

    print(f"Le résultat de {operation_texte} entre {nombre1} et {nombre2} est {resultat}.")

calculatrice()
