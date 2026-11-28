mot = input("Entrez un mot : ")
mot = mot.lower()

if mot == "":
    print("Veuillez saisir un mot.")
elif mot == mot[::-1]:
    print("Le mot est un palindrome.")
else:
    print("Le mot n'est pas un palindrome.")