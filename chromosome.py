TAILLE_BITS = 5


class Chromosome:
    """
    Représente un chromosome codé sur 5 bits, stocké ici comme un entier.
    Le calcul de fitness est f(x) = -x^2 + 4x.
    """

    def __init__(self, gene: int):
        self.gene = int(gene)
        self.fitness = self.calculer_fitness()

    def calculer_fitness(self) -> float:
        x = self.gene
        return -(x * x) + 4 * x

    @property
    def valeur(self) -> int:
        return self.gene

    def to_binary_string(self) -> str:
        # Format sur 5 bits pour correspondre à l'encodage du sujet
        return format(self.gene, f"0{TAILLE_BITS}b")

    def __repr__(self) -> str:
        return f"Chromosome{{x={self.gene}, bits={self.to_binary_string()}, fitness={self.fitness}}}"
