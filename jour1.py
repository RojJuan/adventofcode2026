from pathlib import Path
from collections import Counter
import math


def input_to_list(ch_fichier: Path) -> list[int]:
    ls_input:list[int] = []
    with open(ch_fichier, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            ls_input.append(int(ligne.strip()))

    return ls_input

def trouver_plus_frequent(liste_nombres:list[int]) -> list[int]:
    counts = Counter(liste_nombres)
    plus_frequent = [nombre for nombre, _ in counts.most_common(3)] #va retourner juste la liste 3 plus coummunes
    return plus_frequent

def trouver_moins_frequent(liste_nombres) -> list[int]:
    counts = Counter(liste_nombres)
    moins_frequent = [nombre for nombre, _ in counts.most_common()[-3:][::-1]] #trois derniers chiffres, ::-1 pour mettre en ordre (moins commun en premier)
    return moins_frequent


def jour1():
    ch_fichier = Path("input.txt")
    ls_input:list[int] = input_to_list(ch_fichier)
    print(ls_input)
    print(trouver_plus_frequent(ls_input))
    total_multi = math.prod(trouver_plus_frequent(ls_input))
    print(total_multi)

    total_moins = math.prod(trouver_moins_frequent(ls_input))
    print(total_moins)


if __name__ == "__main__":
    jour1()