language = "Python"
print(language)

# for, un nom de la variable, in, la séquence à parcourir(ici un string), et deux points.
# En dessous, indentées, les actions à répéter.
# Comme pour while et if, toutes les lignes décalées de la même façon font partie du bloc répété.
# Chaque répétition s'appelle une itération.

# Quand une boucle for parcourt une chaîne de caractères, Python prend chaque lettre à tour de rôle.
# La ligne for se lit comme une phrase: pour chaque lettre dans la variable language.

for letter in language:
    print(letter)