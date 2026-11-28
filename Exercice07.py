courriel = input("Entrez une adresse courriel : ")
position_arobase = courriel.find("@")

if position_arobase != -1 and "." in courriel[position_arobase + 1:]:
    print("L'adresse semble valide.")
else:
    print("L'adresse ne semble pas valide.")