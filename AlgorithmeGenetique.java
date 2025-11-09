import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class AlgorithmeGenetique {
    private Population population;
    private double Pc;  // probabilité de croisement
    private double Pm;  // probabilité de mutation
    private int maxGenerations;
    private Random rand = new Random();

    // Statistiques collectées
    private List<Double> meilleursFitnessParGen;
    private List<Double> moyenneFitnessParGen;
    private int nombreCroisements;
    private int nombreMutations;
    private int nouvellesSolutionsAcceptees;  // total sur tout le run

    public AlgorithmeGenetique(Population popInitiale, double Pc, double Pm, int maxGen) {
        this.population = popInitiale;
        this.Pc = Pc;
        this.Pm = Pm;
        this.maxGenerations = maxGen;
        this.meilleursFitnessParGen = new ArrayList<>();
        this.moyenneFitnessParGen = new ArrayList<>();
        this.nombreCroisements = 0;
        this.nombreMutations = 0;
        this.nouvellesSolutionsAcceptees = 0;
    }

    // Exécute l'algorithme génétique et retourne le meilleur chromosome trouvé
    public Chromosome executer() {
        // Enregistrer stats de la génération initiale (génération 0)
        double bestFit = population.getMeilleur().getFitness();
        double avgFit = population.getMoyenneFitness();
        meilleursFitnessParGen.add(bestFit);
        moyenneFitnessParGen.add(avgFit);

        // Boucle d'évolution sur maxGenerations générations
        for (int gen = 1; gen <= maxGenerations; gen++) {
            List<Chromosome> nouveauxIndividus = new ArrayList<>();

            // Tant qu'on n'a pas rempli la nouvelle population
            while (nouveauxIndividus.size() < population.taille()) {
                // Sélectionner deux parents par tournoi
                Chromosome parent1 = population.selectionTournoi();
                Chromosome parent2 = population.selectionTournoi();
                // (on pourrait s'assurer que parent1 != parent2 si nécessaire)

                // Appliquer le croisement uniforme avec probabilité Pc
                Chromosome enfant1, enfant2;
                if (rand.nextDouble() < Pc) {
                    // croisement uniforme
                    Chromosome[] enfants = croisementUniforme(parent1, parent2);
                    enfant1 = enfants[0];
                    enfant2 = enfants[1];
                    nombreCroisements++;
                } else {
                    // pas de croisement: on clone simplement les parents
                    enfant1 = new Chromosome(parent1.getValeur());
                    enfant2 = new Chromosome(parent2.getValeur());
                }

                // Mutation des deux enfants avec probabilité Pm par gène
                enfant1 = mutation(enfant1);
                enfant2 = mutation(enfant2);

                // Ajouter les enfants à la nouvelle population
                nouveauxIndividus.add(enfant1);
                if (nouveauxIndividus.size() < population.taille()) {
                    nouveauxIndividus.add(enfant2);
                }
            }

            // Comptabiliser les nouvelles solutions acceptées dans cette génération
            compterNouvellesSolutions(nouveauxIndividus);

            // Remplacer l'ancienne population par la nouvelle
            population.setIndividus(nouveauxIndividus);

            // Enregistrer les stats de cette génération
            bestFit = population.getMeilleur().getFitness();
            avgFit = population.getMoyenneFitness();
            meilleursFitnessParGen.add(bestFit);
            moyenneFitnessParGen.add(avgFit);
        }

        // Retourne le meilleur individu trouvé à la fin
        return population.getMeilleur();
    }

    // Croisement uniforme entre deux parents, retourne deux enfants
    private Chromosome[] croisementUniforme(Chromosome p1, Chromosome p2) {
        int gene1 = p1.getValeur();
        int gene2 = p2.getValeur();
        int mask = 0;
        // Création d'un masque binaire aléatoire sur 5 bits pour l'échange
        for (int i = 0; i < Chromosome.TAILLE_BITS; i++) {
            // bit du masque = 1 avec proba 0.5
            if (rand.nextBoolean()) {
                mask |= (1 << i);
            }
        }
        // Enfant1 prend bits de p1 pour les bits de masque=1, et de p2 pour masque=0
        int enfantVal1 = (gene1 & mask) | (gene2 & ~mask);
        // Enfant2 prend l'inverse (bits de p2 quand masque=1, de p1 sinon)
        int enfantVal2 = (gene2 & mask) | (gene1 & ~mask);

        // S'assurer que les enfants restent dans [1,30]
        if (enfantVal1 < 1) enfantVal1 = 1;
        if (enfantVal1 > 30) enfantVal1 = 30;
        if (enfantVal2 < 1) enfantVal2 = 1;
        if (enfantVal2 > 30) enfantVal2 = 30;

        Chromosome c1 = new Chromosome(enfantVal1);
        Chromosome c2 = new Chromosome(enfantVal2);
        return new Chromosome[]{ c1, c2 };
    }

    // Mutation bit-à-bit sur un chromosome (par flip de chaque bit avec probabilité Pm)
    private Chromosome mutation(Chromosome original) {
        int gene = original.getValeur();
        int mutant = gene;
        // Parcours des 5 bits du gène
        for (int i = 0; i < Chromosome.TAILLE_BITS; i++) {
            if (rand.nextDouble() < Pm) {
                // inversion du bit i
                mutant ^= (1 << i);
                nombreMutations++;
            }
        }
        // Contraindre la valeur mutée à [1,30]
        if (mutant < 1) mutant = 1;
        if (mutant > 30) mutant = 30;
        return new Chromosome(mutant);
    }

    // Compare la nouvelle génération avec l'ancienne pour compter les solutions nouvelles
    private void compterNouvellesSolutions(List<Chromosome> nouveaux) {
        // On compare les valeurs (x) présentes dans la nouvelle pop vs l'ancienne
        List<Chromosome> anciens = population.getIndividus();
        for (Chromosome enfant : nouveaux) {
            boolean dejaPresent = false;
            for (Chromosome ancien : anciens) {
                if (enfant.getValeur() == ancien.getValeur()) {
                    dejaPresent = true;
                    break;
                }
            }
            if (!dejaPresent) {
                nouvellesSolutionsAcceptees++;
            }
        }
    }

    // Getters pour récupérer les statistiques après exécution
    public List<Double> getVecteurMeilleurs() {
        return meilleursFitnessParGen;
    }
    public List<Double> getVecteurMoyenne() {
        return moyenneFitnessParGen;
    }
    public int getNombreCroisements() {
        return nombreCroisements;
    }
    public int getNombreMutations() {
        return nombreMutations;
    }
    public int getNouvellesSolutionsAcceptees() {
        return nouvellesSolutionsAcceptees;
    }
}
