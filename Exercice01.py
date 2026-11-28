mot = input("Entrez un mot : ")
nombre_voyelles = 0

for lettre in mot.lower():
    if lettre in "aeiouy":
        nombre_voyelles += 1

print(f"Le mot contient {nombre_voyelles} voyelles.")