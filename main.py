"""TP ASCIIArt, 29.09"""


#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s : str) -> list :
    """Fonction Itérative"""  
    # affectation des variables
    cmpt = 1
    art = []
    # cas où s est vide
    if s == '':
        return []
    # cas où s n'est pas vide
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            cmpt += 1
        else:
            art.append((s[i-1], cmpt))
            cmpt = 1
    art.append((s[-1], cmpt))

    return art


def artcode_r(s):
    """Fonction récursive"""
    # affectation des variables
    cmpt = 1
    i = 1
    # cas où s est vide
    if s == '':
        return []
    # cas où s n'est pas vide
    while i < len(s) and s[i] == s[0]:
        cmpt += 1
        i += 1
    return [(s[0], cmpt)] + artcode_r(s[i:])


#### Fonction principale

def main():
    """Teste les deux fonctions avec une chaîne de caractères"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
