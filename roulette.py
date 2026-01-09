import random


def numero_sorti():
    """Va génere un nombre aléatoirement entre 0 et 36"""
    return random.randint(0, 36)

def couleur_numero(numero):
    """Va mettre en place deux tableaux rouge et noir comportant des nombres en 1 et 36"""
    if numero == 0:
        return "vert"
    elif numero in [32 , 19 , 21 , 25 , 34 , 27 , 36 , 30 , 23 , 5 , 16 , 1 , 14 , 9 , 18 , 7 , 12 , 3]:

        return "rouge"
    else:
        return "noir"

def numero_pair_impair(numero):
    """ Va determiner si le nombre choisi aléatoirement est pair et impair"""
    if numero == 0:
        return "neutre"
    if numero % 2 == 0 :
        return "pair"
    else :
        return "impair"


def hauteur_numero(numero):
    """Va determiner si le chiffre est haut bas ou neutre """
    if numero == 0:
        return "neutre"
    elif 1 <= numero <= 18:
        return "bas"
    else:
        return "haut"

def jouer():
    """Va permettre de demander au joueur ses prédictions sur la couleur, sur la parité et sur la hauteur """
    global prediction_couleur,prediction_parité,prediction_hauteur,couleur,parite,hauteur
    print("Bienvenue à la roulette !")
    choix = str(input("Bienvenue dans le jeu de la roulette, souhaitez vous avoir les règles ? "))
    if choix =="oui":
        print("D'accord : Le jeu conciste en trois point essentiel : Un nombre va être tiré aléatoirement entre 0 et 36, à la suite de ça tu vas devoir essayer de deviner si ce nombre est noir, rouge ou vert (vert étant le 0 ) si ce nombre et pair ou impair et si il est bas, haut ou neutre ( bas = entre 1 et 18 compris, haut = entre 19 et 36 et neutre = 0. A la fin du jeu on regardera combien de point tu as 3 étant le maximum et 0 le minimum). Bonne Chance !")
    prediction_couleur = str(input("Prédisez la couleur (rouge, noir, vert) : "))
    prediction_parité = str(input("Prédisez la parité (pair, impair) : "))
    prediction_hauteur = str(input("Prédisez la hauteur (bas, haut, neutre) : "))
    numero = numero_sorti()
    couleur = couleur_numero(numero)
    parite = numero_pair_impair(numero)
    hauteur = hauteur_numero(numero)
    print(f"\nLe numéro tiré était : {numero}")
    print(f"Couleur : {couleur}")
    print(f"Parité : {parite}")
    print(f"Hauteur : {hauteur}\n")


def score():
    """Va calculer combien de point à le joueur en fonction de ses prédiction """
    global prediction_couleur, prediction_parité, prediction_hauteur, couleur, parite, hauteur
    score = 0
    if prediction_couleur == couleur:
        print("Bonne prédiction pour la couleur !")
        score = score + 1
    else:
        print("Mauvaise prédiction pour la couleur.")
    if prediction_parité == parite:
        print("Bonne prédiction pour la parité !")
        score = score + 1
    else:
        print("Mauvaise prédiction pour la parité.")
    if prediction_hauteur == hauteur:
        print("Bonne prédiction pour la hauteur !")
        score = score + 1
    else:
        print("Mauvaise prédiction pour la hauteur.")

    print(f"\nScore final : {score}/3 prédictions correctes.")


