while True:
    try:
        age = int(input(" Veuillez entrer votre âge: "))
        if 1 <= age <= 120:
            print(" âge validé ! Vous avez", age, "ans.")
            break
        else:
            print(" L'âge doit être compris entre 1 et 120. Veuillez réessayer.")
    except ValueError:
        print(" Veuillez entrer un nombre valide.")