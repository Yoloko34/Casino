import random
global argent
argent = 1000
barillet = ["vide", "vide", "vide", "vide","vide","plein"]
random.shuffle(barillet)


def tir():
    """cette onction permet de tirer, elle prend"""
    balle = random.randint(0, len(barillet) - 1)
    temp = barillet[balle]
    barillet.pop(balle)
    return temp
def regles():
    """cette fonction demande si l'utilisateur connais les règles et si non les donnes"""
    regles =str(input("Vous les vous savoir les règles ? (oui / non) "))
    if regles == "oui":
            print("voici les regles de la roulette russe, un revolver peux contenir jusqu'a 6 balles, ici 5 chambres sont vides et 1 est pleine, à chaque tour vous devez indiquer si vous tirez ou non, si vous tirez un multiplicateur augmentera, si vous ne tirez pas, vous gagnerez la somme pariées x le multiplicateur")

def pari():
    """cette fonction permet de gerer le pari et de verifier qu'on ne pari pas plus que ce que l'on a"""
    global argent,pari,multiplicateur
    multiplicateur = 1
    pari = int(input(f"vous avez {argent} combien mettez vous en jeu"))
    if pari > argent:
        print("vous n'avez pas assez")
    if pari <= 0:
        print("il n'est pas possible de parier cette somme")
    else : None
    argent = argent - pari



def jouer():
    """cette fonction est la fonction principale du jeu, elle permet de demander a tirer et de gerer les mathématiques"""
    global argent,multiplicateur,pari
    regles()
    pari()
    for i in range (6):
        choix = str(input("voulez vous tirer ? (oui / non)"))
        if choix == "oui":
            temp = tir()
            if temp == "plein":
                print("vous etes mort")
                argent = argent - pari
                break
            else: multiplicateur = multiplicateur + 0.2
        else :
            print("d'accord")
            argent = argent + pari * multiplicateur
            print(f"il vous reste {argent}€ ")
            break
    return argent