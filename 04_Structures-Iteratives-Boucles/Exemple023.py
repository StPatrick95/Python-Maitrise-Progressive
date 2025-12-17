phrase = input(" Veuillez entrer une phrase : ")

voyelles = " aeiouyAEIOUY "

for caractere in phrase:
    if caractere not in voyelles:
        continue
    print( caractere, end="")

print()