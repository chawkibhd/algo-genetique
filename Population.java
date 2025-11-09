import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class Population {
    private List<Chromosome> individus;
    private static Random rand = new Random();

    // Constructeur: initialise la population avec une liste de valeurs entières
    public Population(int[] valeursInitiales) {
        individus = new ArrayList<>();
        for (int val : valeursInitiales) {
            // on s'assure que val est dans [1,30]
            if (val < 1) val = 1;
            if (val > 30) val = 30;
            individus.add(new Chromosome(val));
        }
    }

    // Retourne l'individu ayant la meilleure fitness de la population
    public Chromosome getMeilleur() {
        Chromosome best = individus.get(0);
        for (Chromosome c : individus) {
            if (c.getFitness() > best.getFitness()) {
                best = c;
            }
        }
        return best;
    }

    // Calcule la fitness moyenne de la population
    public double getMoyenneFitness() {
        double somme = 0.0;
        for (Chromosome c : individus) {
            somme += c.getFitness();
        }
        return somme / individus.size();
    }

    // Sélection par tournoi (taille 2): retourne un parent au hasard parmi les meilleurs des duels
    public Chromosome selectionTournoi() {
        // choisit deux individus au hasard et retourne le meilleur
        int i = rand.nextInt(individus.size());
        int j = rand.nextInt(individus.size());
        // éviter i == j
        if (j == i) {
            j = (j + 1) % individus.size();
        }
        Chromosome c1 = individus.get(i);
        Chromosome c2 = individus.get(j);
        return (c1.getFitness() >= c2.getFitness()) ? c1 : c2;
    }

    // Getter pour la taille de la population
    public int taille() {
        return individus.size();
    }

    // Getter pour la liste des individus (pour lecture seule)
    public List<Chromosome> getIndividus() {
        return individus;
    }

    // Remplace la liste d'individus par une nouvelle (après reproduction)
    public void setIndividus(List<Chromosome> nouvellePopulation) {
        this.individus = nouvellePopulation;
    }
}