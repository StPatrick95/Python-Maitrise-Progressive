import random
import string

def generer_mot_de_passe(longueur=12):
    
    lettres = string.ascii_letters
    chiffres = string.digits
    caracteres_speciaux = string.punctuation

    
    tous_caracteres = lettres + chiffres + caracteres_speciaux

    
    mot_de_passe = [
        random.choice(lettres), 
        random.choice(lettres).upper(),  
        random.choice(chiffres),
        random.choice(caracteres_speciaux)
    ]

    
    mot_de_passe += random.choices(tous_caracteres, k=longueur - 4)  

    
    random.shuffle(mot_de_passe)

    return ''.join(mot_de_passe)

mot_de_passe = generer_mot_de_passe()
print(f"Voici votre mot de passe généré : {mot_de_passe}")
