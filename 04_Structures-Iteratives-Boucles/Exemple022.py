mot_secret = "python"

while True:
    essai = input(" Devinez le mot secret : ")

    if essai.lower() == mot_secret:
        print(" Félicitations! Vous avez deviné le mot secret. ")
        break
    else:
        print(" ce n'est pas le bon mot. Essayez encore")