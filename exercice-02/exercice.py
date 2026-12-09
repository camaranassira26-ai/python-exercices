# Exercice 02 : Classer avec des conditions

# 1 et 2. Classer des températures, en testant les cas limites
for temperature in [-3, 0, 15, 31]:
    if temperature < 0:
        categorie = "gel"
    elif temperature < 15:
        categorie = "froid"
    elif temperature < 25:
        categorie = "doux"
    else:
        categorie = "chaud"
    print(f"{temperature} °C : {categorie}")

print()

# 3 et 4. Année bissextile : divisible par 4 mais pas par 100, ou divisible par 400
for annee in [2024, 1900, 2000]:
    if (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0:
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")
