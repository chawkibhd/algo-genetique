public class MainTP2 {
    public static void main(String[] args) {
        // Population initiale
        int[] init = {18, 6, 11, 27};
        Population pop = new Population(init);

        // Exemple : scénario 1
        double Pc = 0.75;
        double Pm = 0.005;
        int maxGen = 30;

        AlgorithmeGenetique ag = new AlgorithmeGenetique(pop, Pc, Pm, maxGen);

        long t0 = System.currentTimeMillis();
        Chromosome meilleur = ag.executer();
        long t1 = System.currentTimeMillis();

        System.out.println("Scénario 1 :");
        System.out.println("Meilleur individu : " + meilleur);
        System.out.println("Temps d’exécution : " + (t1 - t0) + " ms");

        // Ici tu peux aussi afficher les vecteurs de fitness pour les copier dans Excel
        System.out.println("Vecteur des meilleures fitness : " + ag.getVecteurMeilleurs());
        System.out.println("Vecteur des fitness moyennes : " + ag.getVecteurMoyenne());
        System.out.println("Nombre de croisements : " + ag.getNombreCroisements());
        System.out.println("Nombre de mutations : " + ag.getNombreMutations());
        System.out.println("Nouvelles solutions acceptées : " + ag.getNouvellesSolutionsAcceptees());
    }
}
