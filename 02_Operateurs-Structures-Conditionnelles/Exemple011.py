def calculer_budget():
    
    revenu = float(input("Quel est votre revenu mensuel en dollars ? "))

    depenses = {
        "logement": float(input("Combien dépensez-vous pour le logement par mois ? ")),
        "nourriture": float(input("Combien dépensez-vous pour la nourriture par mois ? ")),
        "transport": float(input("Combien dépensez-vous pour le transport par mois ? ")),
        "autres": float(input("Combien dépensez-vous pour d'autres dépenses par mois ? "))
    }

    total_depenses = sum(depenses.values())

    balance = revenu - total_depenses

    if balance > 0:
        print(f"Vous avez une épargne de {balance:.2f} dollars par mois.")
    elif balance == 0:
        print("Votre budget est équilibré, vous ne faites ni épargne ni déficit.")
    else:
        print(f"Vous avez un déficit de {-balance:.2f} dollars par mois.")

calculer_budget()
