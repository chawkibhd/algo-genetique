import random
from typing import Iterable, List

from chromosome import Chromosome

# Générateur pseudo-aléatoire partagé pour toutes les populations
_RAND = random.Random()


class Population:
    def __init__(self, valeurs_initiales: Iterable[int]):
        self.individus: List[Chromosome] = []
        for val in valeurs_initiales:
            val = max(1, min(30, int(val)))  # borne dans [1, 30]
            self.individus.append(new_individu(val))

    def get_meilleur(self) -> Chromosome:
        return max(self.individus, key=lambda c: c.fitness)

    def get_moyenne_fitness(self) -> float:
        return sum(c.fitness for c in self.individus) / len(self.individus)

    def selection_tournoi(self) -> Chromosome:
        # Sélectionne deux individus au hasard puis renvoie le meilleur
        i = _RAND.randrange(len(self.individus))
        j = _RAND.randrange(len(self.individus))
        if i == j:
            j = (j + 1) % len(self.individus)
        c1 = self.individus[i]
        c2 = self.individus[j]
        return c1 if c1.fitness >= c2.fitness else c2

    def taille(self) -> int:
        return len(self.individus)

    def get_individus(self) -> List[Chromosome]:
        return self.individus

    def set_individus(self, nouvelle_population: List[Chromosome]) -> None:
        self.individus = nouvelle_population


def new_individu(valeur: int) -> Chromosome:
    return Chromosome(valeur)
