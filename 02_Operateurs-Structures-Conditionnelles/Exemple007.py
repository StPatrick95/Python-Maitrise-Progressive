montant_pret = float(input(" Entrez le montant total du prêt en dollars: "))
taux_interet_annuel = float(input(" Entrez le taux d'intérêt annuel: "))
duree_pret = float(input(" Entrez la durée du prêt en année: "))

taux_interet_mensuel = taux_interet_annuel/100/12

nombre_mois = duree_pret*12 

mensualite = ( montant_pret*taux_interet_mensuel*(1+taux_interet_mensuel)**nombre_mois) / ((1+taux_interet_mensuel)**nombre_mois-1)

mensualite_arrondie = round(mensualite, 2)

print(f" Le montant de la mensualité à payer est de: ${mensualite_arrondie}")