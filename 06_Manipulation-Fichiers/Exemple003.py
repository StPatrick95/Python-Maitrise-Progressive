nom = input("Entrez votre nom : ")
age = input("Entrez votre âge : ")

with open("user_data.txt", "w", encoding="utf-8") as f:
    f.write(f"Nom : {nom}\nÂge : {age}")