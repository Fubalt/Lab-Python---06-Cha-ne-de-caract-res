nom = input("Entrez un nom d'utilisateur : ")

if nom.isalnum() and len(nom) >= 5:
    print("Le nom d'utilisateur est valide.")
else:
    print("Le nom d'utilisateur est invalide.")