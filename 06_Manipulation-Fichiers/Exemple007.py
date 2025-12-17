with open("mon_fichier.txt", "r", encoding="utf-8") as f:
    contenu = f.read()

if "Python est génial !" in contenu:
    print("Phrase trouvée")
else:
    print("Phrase non trouvée")