def verifier_resultat():
    
    note = float(input("Entrez la note de l'étudiant (en pourcentage) : "))

    if note >= 50:
        print("Réussi")
    else:
        print("Échoué")

verifier_resultat()
