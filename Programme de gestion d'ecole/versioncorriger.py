eleves = {}
paiements = {}
commandes = ["1", "2", "3", "4", "5", "6"] 
menu = """

Bienvenue dans le Système de Gestion d'École

Veuillez choisir une option :
1. Inscrire un nouvel élève 
2. Afficher la liste des élèves par classe
3. Enregistrer un paiement de frais d'inscription
4. Consulter les informations de paiement d'un élève
5. Exclure/Supprimer un élève
6. Quitter
Entrez le numéro de l'option choisie :

"""

while True:
    print(menu)
    commande = input("Tapez une commande: ")
   
    if commande not in commandes:
        print("Option invalide. Veuillez entrer un nombre entre 1 et 6.")  
        continue
   
    elif commande == "1":
        nom = input("Entrez le nom de l'élève : ")
        age = int(input("Entrez l'âge de l'élève : "))
        genre = input("Entrez le genre de l'élève : ")
        identifiant = input("Entrez l'identifiant unique de l'élève : ")
        classe = int(input("Entrez la classe de l'élève : "))
    
        eleves[identifiant] = {'nom': nom, 'age': age, 'genre': genre, 'classe': classe}
        paiements[identifiant] = 0 
        print(f"Élève {nom} inscrit avec succès dans la classe {classe}.")
       
    elif commande == "2":
        if len(eleves) == 0:
            print("Vous n'avez encore rien ajouté !")
        else:
            classes = {}
            for identifiant, info in eleves.items():
                classe = info['classe']
                if classe not in classes:
                    classes[classe] = []
                classes[classe].append(info)
      
            for classe, liste in classes.items():
                print(f"\nClasse {classe}:")
                for eleve in liste:
                    print(f"- {eleve['nom']} (ID: {eleve['nom']})")  

    elif commande == "3":
        identifiant = input("Entrez l'identifiant de l'élève : ")
        if identifiant in paiements:
            montant = float(input("Entrez le montant du paiement : "))
            paiements[identifiant] += montant
            print(f"Paiement de {montant} enregistré pour {eleves[identifiant]['nom']}.")
        else:
            print("Élève introuvable.")

    elif commande == "4":
        identifiant = input("Entrez l'identifiant de l'élève : ")
        if identifiant in paiements:
            montant_total = paiements[identifiant]
            statut = "Payé" if montant_total > 0 else "Non payé"
            print(f"Élève : {eleves[identifiant]['nom']}, Montant total payé : {montant_total}, Statut : {statut}.")
        else:
            print("Élève introuvable.")
   
    elif commande == "5":
        identifiant = input("Entrez l'identifiant de l'élève à supprimer : ")
        if identifiant in eleves:
            confirmation = input("Êtes-vous sûr de vouloir supprimer cet élève ? (oui/non) : ")
            if confirmation.lower() == 'oui':
                del eleves[identifiant]
                del paiements[identifiant]
                print("Élève supprimé avec succès.")
            else:
                print("Suppression annulée.")
        else:
            print("Élève introuvable.")
   
    elif commande == "6":
        print("Merci d'avoir utilisé le Système de Gestion d'École. Au revoir !")
        break 