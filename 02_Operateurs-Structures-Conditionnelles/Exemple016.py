def calculer_facture_electricite():
   
    consommation_kWh = float(input("Entrez la consommation en kWh : "))


    tarif_premiers_100_kWh = 0.10  
    tarif_plus_100_kWh = 0.15  

    if consommation_kWh <= 100:
        facture = consommation_kWh * tarif_premiers_100_kWh
    else:
        
        facture = 100 * tarif_premiers_100_kWh

        facture += (consommation_kWh - 100) * tarif_plus_100_kWh

    
    print(f"La facture d'électricité est de {facture:.2f} $.")

calculer_facture_electricite()
