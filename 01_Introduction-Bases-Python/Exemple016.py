montant = float(input(" Entrez le montant de votre addition : "))
pourcentage = float(input(" quel pourcentage de pourboire souhaitez-vous laisser: "))

pourboire = montant * (pourcentage/100)
total = montant + pourboire

print(f" addition: {montant}")
print(f" pourboire: {pourcentage}")
print(f" Total à payer: { total}")