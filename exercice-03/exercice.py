# Exercice 03 : Une semaine de températures

temperatures = [12.5, 14, 9.5, 17, 21, 19.5, 11]

# 1. Moyenne arrondie à 2 décimales, minimum et maximum
moyenne = sum(temperatures) / len(temperatures)
print(f"Moyenne : {moyenne:.2f}")
print(f"Min : {min(temperatures)} / Max : {max(temperatures)}")

# 2. Compter avec une boucle les jours au-dessus de 15 °C
jours_chauds = 0
for temperature in temperatures:
    if temperature > 15:
        jours_chauds += 1
print(f"Jours > 15 °C : {jours_chauds}")

# 3. Liste en Fahrenheit : f = c * 9 / 5 + 32
fahrenheit = [c * 9 / 5 + 32 for c in temperatures]
print(f"Fahrenheit : {fahrenheit}")

# 4. Afficher chaque jour avec enumerate
for i, temperature in enumerate(temperatures):
    print(f"Jour {i + 1} : {temperature} °C")
