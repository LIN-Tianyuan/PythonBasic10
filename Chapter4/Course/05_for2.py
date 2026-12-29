# range(n) compte à partir de 0, jusqu'à n, mais sans inclure n.
# 0 - 10
for i in range(11):
    print(i)

print("-------------")

# On peut aussi donner deux valeurs: un début et une fin.
# Le début est inclus, la fin non.
# 1 - 10
for i in range(1, 11):
    print(i)

print("-------------")

# range() accepte un troisième paramètre: le pas, en anglais step.
# Il indique de combien on avance à chaque tour.
# Par défaut, on avance de 1.
# 1 3 5 7 9
for i in range(1, 10, 2):
    print(i)