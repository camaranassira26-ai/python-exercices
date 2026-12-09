# Exercice 01 : Variables et calculs

# 1. Créer les variables
produit = "Clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2

# 2. Calculer total_ht puis total_ttc
total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)

# 3. Afficher une phrase avec une f-string, total arrondi à 2 décimales
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")

# 4. Le prix arrive sous forme de texte : on le convertit en float
prix_texte = "19.90"
prix_ht = float(prix_texte)

total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")
