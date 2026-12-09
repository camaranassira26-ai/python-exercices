# Exercice 04 : Le chiffre d'affaires d'un café

ventes = [
    {"produit": "café", "prix": 2.5, "quantite": 120},
    {"produit": "thé", "prix": 2.0, "quantite": 80},
    {"produit": "jus", "prix": 3.5, "quantite": 45},
]

# 1. Dictionnaire ca_par_produit : produit -> prix x quantité
ca_par_produit = {}
for vente in ventes:
    ca_par_produit[vente["produit"]] = vente["prix"] * vente["quantite"]
print(ca_par_produit)

# 2. Chiffre d'affaires total
total = sum(ca_par_produit.values())
print(f"Total : {total:.2f} euros")

# 3. Produit qui rapporte le plus
meilleur_produit = max(ca_par_produit, key=ca_par_produit.get)
print(f"Meilleur produit : {meilleur_produit}")
