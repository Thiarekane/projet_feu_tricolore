class Scenario:
    def __init__(self, nom, d_vert, d_orange, d_rouge, vitesse, freq):
        self.nom = nom
        self.duree_vert = d_vert
        self.duree_orange = d_orange
        self.duree_rouge = d_rouge
        self.vitesse_vehicule = vitesse
        self.frequence_apparition = freq

class GestionnaireScenarios:
    def __init__(self):
        self.scenarios = {
            "Circulation normale": Scenario("Circulation normale", 150, 40, 150, 3.5, 0.05),
            "Heure de pointe": Scenario("Heure de pointe", 250, 20, 100, 2.5, 0.15),
            "Mode nuit": Scenario("Mode nuit", 0, 1, 0, 5.0, 0.01),
            "Mode manuel": Scenario("Mode manuel", 999, 0, 999, 3.5, 0.05)
        }
    
    def obtenir_scenario(self, nom):
        # On utilise .get() pour éviter un plantage si le nom est mal orthographié
        return self.scenarios.get(nom, self.scenarios["Circulation normale"])