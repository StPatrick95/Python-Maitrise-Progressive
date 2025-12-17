with open("mon_fichier.txt", "r", encoding="utf-8") as source:
    with open("copie.txt", "w", encoding="utf-8") as copie:
        copie.write(source.read())