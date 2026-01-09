import random


def jouer():
    """Cette fonction va demander au joueur de chosir entre pierre feuille ciseaux pour ciseaux = 2/ pierre = 0/ feuille = 1 , à la suite de ça un bot va lancer un random entre 0 et 2.Le code va faire une diferrence suivi d'un modulo par 3 pour savoir qui a gagné entre le bot et le joueur  """
    t = ["caillou", "feuille", "ciseaux"]
    choix = str(input("Bienvenue dans le pierre feuille siceaux, souhaitez vous connaitre les règles ? (oui / non)"))
    if choix == "oui":
         print("D'accord : Le jeu tourne autour de trois signes : La pierre, le ciseaux ou la feuille. Ce jeu se base sur le système de 3, c'est à dire que : la feuille bat la pierre , la pierre bat les ciseaux et le ciseaux bat la feuille  ")
    joueur = str(input("Choisissez entre : pierre ; feuille ; ou ciseaux "))
    if joueur =="pierre":
        joueur = 0
    elif joueur =="feuille":
        joueur = 1
    else: joueur = 2
    bot = (random.randint(0,2))
    truc = (joueur - bot) % 3
    if truc == 0:
        print(f"égalité bot a fait {t[bot]}")
    elif truc == 1:
        print(f"victoire, bot a fait {t[bot]}")
    else:
        print(f"defaite, bot a fait {t[bot]}")