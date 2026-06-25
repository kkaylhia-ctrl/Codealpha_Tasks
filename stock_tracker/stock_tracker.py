# Prix des actions (hardcodé)
prix_actions = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}

print("=== Stock Portfolio Tracker ===")
print("Actions disponibles :", list(prix_actions.keys()))
print("Tapez 'fin' pour arrêter.\n")

while True:
    action = input("Nom de l'action : ").upper()
    if action == "FIN":
        break
    if action not in prix_actions:
        print("Action non disponible !")
        continue
    quantite = int(input(f"Quantité de {action} : "))
    portfolio[action] = quantite

# Calcul et affichage
print("\n=== Résumé du portfolio ===")
total = 0
for action, quantite in portfolio.items():
    valeur = prix_actions[action] * quantite
    total += valeur
    print(f"{action} : {quantite} actions x ${prix_actions[action]} = ${valeur}")

print(f"\nInvestissement total : ${total}")