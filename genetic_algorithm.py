import random
from typing import List

from chromosome import Chromosome, TAILLE_BITS
from population import Population, new_individu


class AlgorithmeGenetique:
    def __init__(self, population: Population, pc: float, pm: float, max_generations: int, rng: random.Random | None = None):
        self.population = population
        self.Pc = pc
        self.Pm = pm
        self.max_generations = max_generations
        self.rand = rng or random.Random()

        self.meilleurs_fitness_par_gen: List[float] = []
        self.moyenne_fitness_par_gen: List[float] = []
        self.nombre_croisements = 0
        self.nombre_mutations = 0
        self.nouvelles_solutions_acceptees = 0

    def executer(self) -> Chromosome:
        # Génération 0
        self.meilleurs_fitness_par_gen.append(self.population.get_meilleur().fitness)
        self.moyenne_fitness_par_gen.append(self.population.get_moyenne_fitness())

        for _ in range(1, self.max_generations + 1):
            nouveaux: List[Chromosome] = []

            while len(nouveaux) < self.population.taille():
                parent1 = self.population.selection_tournoi()
                parent2 = self.population.selection_tournoi()

                if self.rand.random() < self.Pc:
                    enfant1, enfant2 = self.croisement_uniforme(parent1, parent2)
                    self.nombre_croisements += 1
                else:
                    enfant1 = new_individu(parent1.valeur)
                    enfant2 = new_individu(parent2.valeur)

                enfant1 = self.mutation(enfant1)
                enfant2 = self.mutation(enfant2)

                nouveaux.append(enfant1)
                if len(nouveaux) < self.population.taille():
                    nouveaux.append(enfant2)

            self.compter_nouvelles_solutions(nouveaux)
            self.population.set_individus(nouveaux)

            self.meilleurs_fitness_par_gen.append(self.population.get_meilleur().fitness)
            self.moyenne_fitness_par_gen.append(self.population.get_moyenne_fitness())

        return self.population.get_meilleur()

    def croisement_uniforme(self, p1: Chromosome, p2: Chromosome) -> tuple[Chromosome, Chromosome]:
        gene1 = p1.valeur
        gene2 = p2.valeur
        mask = 0
        for i in range(TAILLE_BITS):
            if self.rand.random() < 0.5:
                mask |= 1 << i

        enfant_val1 = (gene1 & mask) | (gene2 & ~mask)
        enfant_val2 = (gene2 & mask) | (gene1 & ~mask)

        enfant_val1 = max(1, min(30, enfant_val1))
        enfant_val2 = max(1, min(30, enfant_val2))

        return new_individu(enfant_val1), new_individu(enfant_val2)

    def mutation(self, original: Chromosome) -> Chromosome:
        gene = original.valeur
        mutant = gene
        for i in range(TAILLE_BITS):
            if self.rand.random() < self.Pm:
                mutant ^= 1 << i
                self.nombre_mutations += 1

        mutant = max(1, min(30, mutant))
        return new_individu(mutant)

    def compter_nouvelles_solutions(self, nouveaux: List[Chromosome]) -> None:
        anciens = self.population.get_individus()
        anciennes_valeurs = {c.valeur for c in anciens}
        for enfant in nouveaux:
            if enfant.valeur not in anciennes_valeurs:
                self.nouvelles_solutions_acceptees += 1

    def get_vecteur_meilleurs(self) -> List[float]:
        return self.meilleurs_fitness_par_gen

    def get_vecteur_moyenne(self) -> List[float]:
        return self.moyenne_fitness_par_gen

    def get_nombre_croisements(self) -> int:
        return self.nombre_croisements

    def get_nombre_mutations(self) -> int:
        return self.nombre_mutations

    def get_nouvelles_solutions_acceptees(self) -> int:
        return self.nouvelles_solutions_acceptees
