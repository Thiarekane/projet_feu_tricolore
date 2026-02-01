class GestionnaireFeux:
    def __init__(self):
        self.etat_paire1 = "VERT"
        self.etat_paire2 = "ROUGE"
        self.temps_ecoule = 0

    def actualiser(self, scenario):
        # Exemple de logique Heure de pointe [cite: 61, 63]
        duree_vert = 10 if scenario == "Heure de pointe" else 5
        
        if scenario == "Nuit":
            self.etat_paire1 = "ORANGE_CLIGNOTANT"
            self.etat_paire2 = "ORANGE_CLIGNOTANT"
            return

        # Cycle automatique simple
        # Si Paire 1 finit son Vert -> Orange -> Rouge
        # Puis Paire 2 passe au Vert