def verifier_eligibilite_bourse():

    note_matiere1 = float(input("Entrez la note pour la première matière (en pourcentage) : "))
    note_matiere2 = float(input("Entrez la note pour la deuxième matière (en pourcentage) : "))
    note_matiere3 = float(input("Entrez la note pour la troisième matière (en pourcentage) : "))

    moyenne = (note_matiere1 + note_matiere2 + note_matiere3) / 3

    seuil_bourse = float(input("Quel est le seuil minimum pour obtenir la bourse (en pourcentage) ? "))

    if moyenne >= seuil_bourse:
        print(f"Votre moyenne est de {moyenne:.2f} %. Vous êtes éligible à la bourse.")
    else:
        print(f"Votre moyenne est de {moyenne:.2f} %. Vous n'êtes pas éligible à la bourse.")

verifier_eligibilite_bourse()
