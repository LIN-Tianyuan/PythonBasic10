score = int(input("Veuillez entrer votre note: "))
if score > 60:
    print("Vous avez réussi.")
    if score >= 80:
        print("Vous êtes très bon.")
    else:
        print("Vous êtes juste dans la moyenne.")
else:
    print("Echec à la réussite.")
    if score < 30:
        print("De très mauvaises notes.")
    else:
        print("Il faut continuer à faire du bon travail.")