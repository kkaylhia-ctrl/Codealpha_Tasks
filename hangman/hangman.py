import random

mots = ["python", "clavier", "souris", "ecran", "reseau"]

mot_secret = random.choice(mots)
affichage = ["_"] * len(mot_secret)
erreurs = 0
max_erreurs = 6
lettres_jouees = []

while erreurs < max_erreurs and "_" in affichage:
    print("\n" + " ".join(affichage))
    print(f"Erreurs : {erreurs}/{max_erreurs}")
    print(f"Lettres jouées : {lettres_jouees}")
    
    lettre = input("Propose une lettre : ").lower()
    
    if lettre in lettres_jouees:
        print("Tu as déjà joué cette lettre !")
    elif lettre in mot_secret:
        for i, l in enumerate(mot_secret):
            if l == lettre:
                affichage[i] = lettre
        print("Bonne lettre !")
    else:
        erreurs += 1
        print("Mauvaise lettre !")
    
    lettres_jouees.append(lettre)

if "_" not in affichage:
    print(f"\nBravo ! Tu as trouvé le mot : {mot_secret}")
else:
    print(f"\nPerdu ! Le mot était : {mot_secret}")