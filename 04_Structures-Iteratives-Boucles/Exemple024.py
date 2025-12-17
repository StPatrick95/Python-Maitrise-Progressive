mots = ["pomme", "banane", "orange", "cerise"]

for mot in mots:
    if mot == "orange":
        print(" Le mot 'orange' à été trouvé. ")
        break
else: 
    print(" Le mot 'orange' n'a pas été dans la liste. ")