with open("mon_fichier.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        print(ligne.strip())