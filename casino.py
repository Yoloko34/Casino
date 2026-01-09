import roulette
import roulette_russe
import shifumi
jeu = str(input("A quel jeu voulez vous jouer parmi la liste suivante : (roulette classique ; roulette russe ; pierre feuille ciseau) "))
if jeu == "roulette classique":
    roulette.jouer()
    roulette.score()
elif jeu == "roulette russe":
    roulette_russe.jouer()
elif jeu == "pierre feuille ciseau":
    shifumi.jouer()
