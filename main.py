from time import perf_counter

from genetic_algorithm import AlgorithmeGenetique
from population import Population


def run_scenario() -> None:
    valeurs_initiales = [18, 6, 11, 27]
    population = Population(valeurs_initiales)

    pc = 0.75
    pm = 0.005
    max_gen = 30

    algo = AlgorithmeGenetique(population, pc, pm, max_gen)

    t0 = perf_counter()
    meilleur = algo.executer()
    t1 = perf_counter()

    print("Scenario 1 :")
    print(f"Meilleur individu : {meilleur}")
    print(f"Temps d'execution : {int((t1 - t0) * 1000)} ms")
    print(f"Vecteur des meilleures fitness : {algo.get_vecteur_meilleurs()}")
    print(f"Vecteur des fitness moyennes : {algo.get_vecteur_moyenne()}")
    print(f"Nombre de croisements : {algo.get_nombre_croisements()}")
    print(f"Nombre de mutations : {algo.get_nombre_mutations()}")
    print(f"Nouvelles solutions acceptees : {algo.get_nouvelles_solutions_acceptees()}")


if __name__ == "__main__":
    run_scenario()
