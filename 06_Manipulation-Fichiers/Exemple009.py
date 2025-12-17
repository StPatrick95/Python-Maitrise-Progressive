phrase = input("Entrez un mot ou une phrase : ")

with open("mon_fichier.txt", "a", encoding="utf-8") as f:
    f.write("\n" + phrase)