mot_de_passe = input("Entrez un mot de passe : ")

majuscule = False
minuscule = False
chiffre = False
special = False

for caractere in mot_de_passe:
    if caractere.isupper():
        majuscule = True
    if caractere.islower():
        minuscule = True
    if caractere.isdigit():
        chiffre = True
    if not caractere.isalnum() and not caractere.isspace():
        special = True

if len(mot_de_passe) >= 8:
    print("Au moins 8 caractères : respecté")
else:
    print("Au moins 8 caractères : non respecté")

if majuscule:
    print("Une lettre majuscule : respecté")
else:
    print("Une lettre majuscule : non respecté")

if minuscule:
    print("Une lettre minuscule : respecté")
else:
    print("Une lettre minuscule : non respecté")

if chiffre:
    print("Un chiffre : respecté")
else:
    print("Un chiffre : non respecté")

if special:
    print("Un caractère spécial : respecté")
else:
    print("Un caractère spécial : non respecté")