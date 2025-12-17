def est_palindrome(mot): 

    mot = ''.join(char.lower() for char in mot if char.isalnum())

    return mot == mot[::-1]

mot_utilisateur = input(" Entrez un mot pour vérifier s'il est palindrome: ")

if est_palindrome(mot_utilisateur):
   print(f" { mot_utilisateur}")
else:
    print(f" {mot_utilisateur}")