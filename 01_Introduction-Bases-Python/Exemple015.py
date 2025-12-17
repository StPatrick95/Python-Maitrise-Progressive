prix1 = float(input(" veuillez saisir le premier prix: "))
prix2 = float(input(" veuillez saisir le deuxième prix: "))

if prix1 < prix2:
   print(f" le produit le moins cher est celui à {prix1}")
elif prix2 > prix1: 
   print(f" le produit le moins cher est celui à {prix2}")