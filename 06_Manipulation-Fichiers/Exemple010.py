with open("mon_fichier.txt", "r", encoding="utf-8") as f:
    lignes = [ligne for ligne in f if ligne.strip()]

with open("mon_fichier.txt", "w", encoding="utf-8") as f:
    f.writelines(lignes)