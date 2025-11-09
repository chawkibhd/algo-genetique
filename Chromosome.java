public class Chromosome {
    private int gene;       // valeur entière représentant le chromosome (0-31)
    private double fitness; // fitness de ce chromosome

    public static final int TAILLE_BITS = 5;

    // Constructeur
    public Chromosome(int gene) {
        this.gene = gene;
        this.fitness = calculerFitness();
    }

    // Calcule la fitness f(x) = -x^2 + 4x pour le gene actuel
    public double calculerFitness() {
        int x = gene;
        return - (x * x) + 4 * x;
    }

    // Getter pour la fitness
    public double getFitness() {
        return fitness;
    }

    // Getter pour la valeur x (phénotype)
    public int getValeur() {
        return gene;
    }

    // Représentation binaire sur 5 bits du chromosome
    public String toBinaryString() {
        String binary = Integer.toBinaryString(gene);
        // complète avec des 0 en tête pour avoir 5 bits
        while (binary.length() < TAILLE_BITS) {
            binary = "0" + binary;
        }
        return binary;
    }

    @Override
    public String toString() {
        // Exemple: "Chromosome{x=6, bits=00110, fitness=-12.0}"
        return "Chromosome{x=" + gene + ", bits=" + toBinaryString() 
               + ", fitness=" + fitness + "}";
    }
}
