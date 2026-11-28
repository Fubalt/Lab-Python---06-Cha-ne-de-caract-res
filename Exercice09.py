phrase = input("Entrez une phrase : ")
mots = phrase.split()

if len(mots) == 0:
    print("La phrase ne contient aucun mot.")
else:
    mot_plus_long = mots[0]

    for mot in mots:
        if len(mot) > len(mot_plus_long):
            mot_plus_long = mot

    print(f"Mot le plus long : {mot_plus_long}")