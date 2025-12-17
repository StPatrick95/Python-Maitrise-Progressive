distance = float(input(" Entrez le nombre de kilometres à parcourir: "))
consommation = float(input(" Entrez la consommation moyenne de carburant en litres par kilometre: "))
prix_carburant = float(input(" Entrez le prix du carburant par litre en dollars: "))

quantite_carburant = distance*consommation

cout_total = quantite_carburant*prix_carburant

cout_total_arrondie = round(cout_total, 2)

print(f" Le coût total du trajet est de: ${cout_total_arrondie}")