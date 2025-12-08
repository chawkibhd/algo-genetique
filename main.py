from __future__ import annotations

import os
import random
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter

# Configure matplotlib avant l'import pour éviter les répertoires non accessibles
_BASE_DIR = Path(__file__).parent
_MPL_DIR = _BASE_DIR / ".mplconfig"
_CACHE_DIR = _BASE_DIR / ".cache"
_MPL_DIR.mkdir(exist_ok=True)
_CACHE_DIR.mkdir(exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(_MPL_DIR))
os.environ.setdefault("XDG_CACHE_HOME", str(_CACHE_DIR))

import matplotlib  # noqa: E402

# Utilise un backend sans affichage pour générer les figures en PNG
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from genetic_algorithm import AlgorithmeGenetique
from population import Population

# Même population de départ pour tous les scénarios
VALEURS_INITIALES = [18, 6, 11, 27]

SCENARIOS = [
    ("Scénario 1", 0.75, 0.005, 30),
    ("Scénario 2", 0.75, 0.005, 50),
    ("Scénario 3", 0.90, 0.010, 30),
    ("Scénario 4", 0.90, 0.010, 50),
]


@dataclass
class ScenarioResult:
    name: str
    pc: float
    pm: float
    max_gen: int
    best_vector: list[float]
    mean_vector: list[float]
    best_final: float
    exec_ms: int
    crossovers: int
    mutations: int
    new_solutions: int


def run_scenario(name: str, pc: float, pm: float, max_gen: int, seed: int) -> ScenarioResult:
    rng = random.Random(seed)
    population = Population(VALEURS_INITIALES, rng=rng)
    algo = AlgorithmeGenetique(population, pc, pm, max_gen, rng=rng)

    t0 = perf_counter()
    meilleur = algo.executer()
    t1 = perf_counter()

    best_vector = algo.get_vecteur_meilleurs()
    mean_vector = algo.get_vecteur_moyenne()

    exec_ms = int((t1 - t0) * 1000)

    print(name)
    print(f"Pc = {pc}, Pm = {pm}, max-gen = {max_gen}")
    print(f"Meilleur individu : {meilleur}")
    print(f"Temps d'execution : {exec_ms} ms")
    print(f"Vecteur des meilleures fitness : {best_vector}")
    print(f"Vecteur des fitness moyennes : {mean_vector}")
    print(f"Nombre de croisements : {algo.get_nombre_croisements()}")
    print(f"Nombre de mutations : {algo.get_nombre_mutations()}")
    print(f"Nouvelles solutions acceptees : {algo.get_nouvelles_solutions_acceptees()}")
    print("-" * 60)

    return ScenarioResult(
        name=name,
        pc=pc,
        pm=pm,
        max_gen=max_gen,
        best_vector=best_vector,
        mean_vector=mean_vector,
        best_final=best_vector[-1],
        exec_ms=exec_ms,
        crossovers=algo.get_nombre_croisements(),
        mutations=algo.get_nombre_mutations(),
        new_solutions=algo.get_nouvelles_solutions_acceptees(),
    )


def plot_fitness_curves(results: list[ScenarioResult], output_dir: Path) -> None:
    # Meilleure fitness par génération (vecteur des fitness / fitness maximale par génération)
    plt.figure(figsize=(8, 4))
    for res in results:
        plt.plot(range(len(res.best_vector)), res.best_vector, marker="o", label=res.name)
    plt.xlabel("Génération")
    plt.ylabel("Fitness maximale")
    plt.title("Fitness maximale par génération")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(output_dir / "fitness_max_par_generation.png", dpi=200)
    plt.close()

    # Fitness moyenne par génération
    plt.figure(figsize=(8, 4))
    for res in results:
        plt.plot(range(len(res.mean_vector)), res.mean_vector, marker="o", label=res.name)
    plt.xlabel("Génération")
    plt.ylabel("Fitness moyenne")
    plt.title("Fitness moyenne par génération")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(output_dir / "fitness_moyenne_par_generation.png", dpi=200)
    plt.close()

    # Fitness maximale finale (barres)
    plt.figure(figsize=(6, 4))
    names = [r.name for r in results]
    values = [r.best_final for r in results]
    plt.bar(names, values, color="#4C72B0")
    plt.ylabel("Fitness maximale finale")
    plt.title("Comparaison des fitness maximales finales")
    plt.tight_layout()
    plt.savefig(output_dir / "fitness_max_finale.png", dpi=200)
    plt.close()


def plot_bars(results: list[ScenarioResult], attr: str, ylabel: str, title: str, filename: str, color: str = "#4C72B0") -> None:
    plt.figure(figsize=(6, 4))
    names = [r.name for r in results]
    values = [getattr(r, attr) for r in results]
    plt.bar(names, values, color=color)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(filename, dpi=200)
    plt.close()


def save_all_plots(results: list[ScenarioResult]) -> None:
    output_dir = Path("figures")
    output_dir.mkdir(exist_ok=True)

    plot_fitness_curves(results, output_dir)
    plot_bars(results, "exec_ms", "Temps (ms)", "Temps d'exécution par scénario", output_dir / "temps_execution.png", color="#55A868")
    plot_bars(results, "crossovers", "Nombre de croisements", "Croisements par scénario", output_dir / "croisements.png", color="#8172B3")
    plot_bars(results, "mutations", "Nombre de mutations", "Mutations par scénario", output_dir / "mutations.png", color="#CC6677")
    plot_bars(results, "new_solutions", "Nouvelles solutions", "Nouvelles solutions acceptées", output_dir / "nouvelles_solutions.png", color="#DD8452")


def analyse_rapide(results: list[ScenarioResult]) -> None:
    best_global = max(results, key=lambda r: r.best_final)
    variety_max = max(results, key=lambda r: r.new_solutions)
    variety_min = min(results, key=lambda r: r.new_solutions)

    print("Analyse rapide :")
    print(f"- Impact Pc/Pm : les scénarios à Pc élevé et Pm plus élevé (3 et 4) génèrent plus de croisements/mutations, donc plus de nouvelles solutions (max: {variety_max.name} = {variety_max.new_solutions}).")
    print(f"- max-generation : avec plus de générations (2 et 4), la convergence a plus de temps pour stabiliser la meilleure fitness (max atteint dans {best_global.name} = {best_global.best_final}).")
    print(f"- Diversité : le plus de variété = {variety_max.name} ({variety_max.new_solutions} nouvelles solutions), le moins = {variety_min.name} ({variety_min.new_solutions}).")
    print(f"- Les mutations et croisements élevés augmentent la diversification mais peuvent retarder la convergence si trop forts ; mutation trop faible fige rapidement la population.")
    print(f"- La convergence est favorisée par un Pm faible, un Pc modéré/élevé et un nombre de générations suffisant pour exploiter ; la diversification par Pm/Pc plus élevés et des générations supplémentaires.")
    print("- Consulte les graphiques dans le dossier 'figures' pour détailler l'évolution par génération.")


def main() -> None:
    results: list[ScenarioResult] = []

    for idx, (name, pc, pm, max_gen) in enumerate(SCENARIOS):
        seed = 42  # graine fixe pour comparer les scénarios dans les mêmes conditions
        res = run_scenario(name, pc, pm, max_gen, seed)
        results.append(res)

    save_all_plots(results)
    analyse_rapide(results)


if __name__ == "__main__":
    main()
