def est_premier(nombre):
    if nombre < 2:
        return False
    for i in range(2, int(nombre**0.5) + 1):
        if nombre % i == 0:
            return False
    return True

def verifier_nombre_premier():
    
    nombre = int(input("Entrez un nombre pour vérifier s'il est premier : "))

    
    if est_premier(nombre):
        print(f"{nombre} est un nombre premier.")
    else:
        print(f"{nombre} n'est pas un nombre premier.")


verifier_nombre_premier()
