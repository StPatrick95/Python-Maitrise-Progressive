phrase = input(" veuillez saisir une phrase: ")
nombre_caracteres = len(phrase)
phrase_sans_espaces = phrase.replace(" ","")

print(f" le nombre total de carectères dans la phrase: {nombre_caracteres}")
print(f" la phrase avec tous ses espaces supprimés: {phrase_sans_espaces}")