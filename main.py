continuer = True

while continuer:
    print("\n=== Menu ===")
    print("1. Afficher le menu du jour")
    print("2. Supprimer le plat du panier")
    print("3. liste des plats du panier")
    print("4. Vider le panier")
    print("5. Afficher la facture")
    print("6. Exit")
    
    choix = input("Votre choix : ")
    
    if choix == "1":
        print("--menu du jour: ")
        menu = [
            {"plat": "Riz poisson", "prix": 2000},
            {"plat": "Attieke poisson", "prix": 2500},
            {"plat": "Alloco poulet", "prix": 3000},
            {"plat": "Placali gombo", "prix": 4000},
        ]
        panier = [ ]
        print(menu)
        plat = input("Ajoutez un plat au panier: ")
        print(f"Mon choix est le: {plat} ")
        quantity = input("Précisez la quantité voulu")
        print(f"Nombre de plat: {quantity}")

    elif choix == "2":
        print("-- ")
    elif choix == "3":
        print("-- ")
    elif choix == "4":
        print("-- ")
    elif choix == "5":
        print("-- ")
    elif choix == "6":
        continuer = False
        print("Bon appétit !")
    else:
        print("Choix invalide. Réessayez.")