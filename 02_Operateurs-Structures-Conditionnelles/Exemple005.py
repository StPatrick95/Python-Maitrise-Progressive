nmbre_hrs_tr = int(input(" Entrez le nombre d'heure que vous avez travailler dans la semaine : "))
taux_horaire_en_dollars = float(input(" Entrez votre Taux horraire en dollars: "))

salaire = taux_horaire_en_dollars*nmbre_hrs_tr

if taux_horaire_en_dollars  >= 40 :
    print(f" {salaire + 50}") 
else:
    print(f" {salaire}")