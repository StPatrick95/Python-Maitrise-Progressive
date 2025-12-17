nombres = input(" Veuillez entrer une série de nombres séparés pasr des éspaces: ")

liste_nombres = [int(nombres) for nombre in nombres.split]

for nombre in liste_nombres:
    if nombre < 0:
        continue
    if nombre % 2 == 0:
        print("pair")
    else:
        print("impair")