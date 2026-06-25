def repondre(message):
    message = message.lower()
    
    if message in ["bonjour", "salut", "hello", "hi"]:
        return "Bonjour ! Comment puis-je t'aider ?"
    elif message in ["comment vas-tu", "comment tu vas", "ça va"]:
        return "Je vais très bien, merci !"
    elif message in ["au revoir", "bye", "ciao"]:
        return "Au revoir ! À bientôt !"
    elif message in ["comment tu t'appelles", "tu es qui", "c'est quoi ton nom"]:
        return "Je suis ChatBot, ton assistant virtuel !"
    else:
        return "Je n'ai pas compris. Peux-tu reformuler ?"

print("=== ChatBot ===")
print("Tapez 'au revoir' pour quitter.\n")

while True:
    message = input("Vous : ")
    reponse = repondre(message)
    print(f"Bot : {reponse}\n")
    if message.lower() in ["au revoir", "bye", "ciao"]:
        break