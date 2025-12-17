def verifier_pin():
    
    pin_correct = "1234"

    
    pin_utilisateur = input("Veuillez entrer votre code PIN : ")

    
    if pin_utilisateur == pin_correct:
        print("Accès autorisé")
    else:
        print("Accès refusé")

verifier_pin()
