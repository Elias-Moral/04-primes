"""on importe le module sqrt(permetant les racines)de la bibliotheque math"""
from math import sqrt


#### Fonction secondaire


def isprime(p):
    """montre si le nombre entrer en parametre est premier
    parametre:
    p un entier (int): le nombre que l'on souhaite verifié
    return:
    rep (boolean): vrai ou fonction en fonction que p est premier ou non """
    if p in (1,0):
        return False
    rep=True
    t=int (sqrt(p))
    for i in range(2, t+1):
        if p%i==0:
            rep = False
    return rep

#### Fonction principale


def main():
    """effectue tout nos test pour la fonction isprime"""

    print(isprime(5))
    print(isprime(2))
    print(isprime(3))
    print(isprime(4))
    print(isprime(16))

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
