import json
import os

# Classe représentant un compte bancaire
class CompteBancaire:
    def __init__(self, identifiant, mot_de_passe):
        self.identifiant = identifiant  # Identifiant sera "NomPrenom"
        self.mot_de_passe = mot_de_passe
        self.solde_fc = 0  # Solde en Franc Congolais
        self.solde_usd = 0  # Solde en Dollars Américains
 
    def deposer(self, montant, devise):
        if devise == "FC":
            self.solde_fc += montant
        elif devise == "$":
            self.solde_usd += montant

    def retirer(self, montant, devise):
        if devise == "FC" and self.solde_fc >= montant:
            self.solde_fc -= montant
            return True
        elif devise == "$" and self.solde_usd >= montant:
            self.solde_usd -= montant
            return True
        return False

    def transferer(self, montant, devise, autre_compte):
        if self.retirer(montant, devise):
            autre_compte.deposer(montant, devise)
            return True
        return False

    def consulter_solde(self):
        return f"Solde: {self.solde_fc} FC | {self.solde_usd} $"

    def changer_mot_de_passe(self, nouveau_mot_de_passe):
        self.mot_de_passe = nouveau_mot_de_passe

# Classe pour gérer la banque
class Banque:
    def __init__(self, fichier_json="comptes.json"):
        self.fichier_json = fichier_json
        self.comptes = self.charger_comptes()

    def charger_comptes(self):
        if os.path.exists(self.fichier_json):
            with open(self.fichier_json, 'r') as f:
                data = json.load(f)
                comptes = {}
                for identifiant, info in data.items():
                    compte = CompteBancaire(identifiant, info["mot_de_passe"])
                    compte.solde_fc = info["solde_fc"]
                    compte.solde_usd = info["solde_usd"]
                    comptes[identifiant] = compte
                return comptes
        return {}

    def sauvegarder_comptes(self):
        data = {compte.identifiant: {
            "mot_de_passe": compte.mot_de_passe,
            "solde_fc": compte.solde_fc,
            "solde_usd": compte.solde_usd
        } for compte in self.comptes.values()}
        with open(self.fichier_json, 'w') as f:
            json.dump(data, f, indent=4)

    def creer_compte(self, nom, prenom, mot_de_passe):
        identifiant = f"{nom}{prenom}".replace(" ", "").lower()  # Crée un identifiant sans espaces, en minuscules
        if identifiant in self.comptes:
            print("Un compte avec ce nom et prénom existe déjà !")
            return False
        self.comptes[identifiant] = CompteBancaire(identifiant, mot_de_passe)
        self.sauvegarder_comptes()
        print(f"Compte créé avec succès ! Votre identifiant est : {identifiant}")
        return True

    def authentifier(self, nom, prenom, mot_de_passe):
        identifiant = f"{nom}{prenom}".replace(" ", "").lower()  # Recrée l'identifiant
        compte = self.comptes.get(identifiant)
        if compte and compte.mot_de_passe == mot_de_passe:
            return compte
        print("Nom, prénom ou mot de passe incorrect !")
        return None

# Fonction pour demander la devise
def demander_devise():
    while True:
        devise = input("Choisissez la devise (FC pour Franc Congolais, $ pour Dollar Américain) : ").upper()
        if devise in ["FC", "$"]:
            return devise
        print("Devise invalide ! Veuillez entrer FC ou $.")

# Menu principal
def afficher_menu():
    print("\nBienvenue Chez Patrick Money !")
    print("Veuillez choisir une option :")
    print("1. Créer un nouveau compte")
    print("2. Consulter le solde")
    print("3. Déposer de l'argent")
    print("4. Retirer de l'argent")
    print("5. Transférer de l'argent")
    print("6. Changer le mot de passe")
    print("7. Quitter")
    return input("Entrez le numéro de l'option choisie : ")

# Programme principal
def main():
    banque = Banque()

    while True:
        choix = afficher_menu()

        if choix == "1":  # Créer un compte
            nom = input("Entrez votre nom : ")
            prenom = input("Entrez votre prénom : ")
            mot_de_passe = input("Entrez un mot de passe : ")
            banque.creer_compte(nom, prenom, mot_de_passe)

        elif choix in ["2", "3", "4", "5", "6"]:  # Opérations nécessitant authentification
            nom = input("Entrez votre nom : ")
            prenom = input("Entrez votre prénom : ")
            mot_de_passe = input("Entrez votre mot de passe : ")
            compte = banque.authentifier(nom, prenom, mot_de_passe)

            if compte:
                if choix == "2":  # Consulter le solde
                    print(compte.consulter_solde())

                elif choix == "3":  # Dépôt
                    devise = demander_devise()
                    montant = float(input("Entrez le montant à déposer : "))
                    if montant > 0:
                        compte.deposer(montant, devise)
                        banque.sauvegarder_comptes()
                        print("Dépôt effectué avec succès !")
                    else:
                        print("Montant invalide !")

                elif choix == "4":  # Retrait
                    devise = demander_devise()
                    montant = float(input("Entrez le montant à retirer : "))
                    if montant > 0 and compte.retirer(montant, devise):
                        banque.sauvegarder_comptes()
                        print("Retrait effectué avec succès !")
                    else:
                        print("Montant invalide ou solde insuffisant !")

                elif choix == "5":  # Transfert
                    nom_dest = input("Entrez le nom du destinataire : ")
                    prenom_dest = input("Entrez le prénom du destinataire : ")
                    destinataire_id = f"{nom_dest}{prenom_dest}".replace(" ", "").lower()
                    destinataire = banque.comptes.get(destinataire_id)
                    if destinataire:
                        devise = demander_devise()
                        montant = float(input("Entrez le montant à transférer : "))
                        if montant > 0 and compte.transferer(montant, devise, destinataire):
                            banque.sauvegarder_comptes()
                            print("Transfert effectué avec succès !")
                        else:
                            print("Montant invalide ou solde insuffisant !")
                    else:
                        print("Compte destinataire introuvable !")

                elif choix == "6":  # Changer mot de passe
                    nouveau_mot_de_passe = input("Entrez le nouveau mot de passe : ")
                    compte.changer_mot_de_passe(nouveau_mot_de_passe)
                    banque.sauvegarder_comptes()
                    print("Mot de passe changé avec succès !")

        elif choix == "7":  # Quitter
            print("Merci d'avoir utilisé Patrick Money . Au revoir !")
            break

        else:
            print("Option invalide ! Veuillez choisir un numéro entre 1 et 7.")

if __name__ == "__main__":
    main()
