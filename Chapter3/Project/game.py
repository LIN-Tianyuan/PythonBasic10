import random

# random.randint(1, 3) donne un nombre entier au hasard entre 1 et 3, 1 et 3 compris.
computer = random.randint(1,3)
player = int(input("Que voulez-vous jouer ? Pierre (1) / Ciseaux (2) / Papier (3): "))
print("L'ordinateur: " + str(computer))
print("Le joureur: " + str(player))
if player == computer:
    print("Egalité.")
elif (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
    print("L'ordinateur gagne !")
elif (player == 1 and computer == 2) or (player == 2 and computer == 3) or (player == 3 and computer == 1):
    print("Le joueur gagne !")
else:
    print("Mauvais choix.")