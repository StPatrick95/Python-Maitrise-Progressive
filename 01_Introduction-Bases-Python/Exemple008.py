nom1 = input(" veuillez saisir le nom de l'artcicle 1. : ")
prix1 = int(input(" veuillee saisir le prix de l'article 1.: "))

nom2 = input(" veuillez saisir le nom de l'artcicle 2. : ")
prix2 = int(input(" veuillee saisir le prix de l'article 2.: "))
total = ( prix1 + prix2)
print(f"Article 1: {nom1} - {prix1} fc : ", end='')

print(f"Article 2: {nom2} - {prix2} fc: ", end='')

print(f"Total: { total}")