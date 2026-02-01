
import tkinter as tk
import random
import database
from gui import SimulationGUI
from turtle_scene import SceneCarrefour, FeuGraphique
from vehicles import Voiture
from scenarios import GestionnaireScenarios
from logger import TrafficLogger

class SimulationManager:
    def __init__(self):
        # Initialisation DB
        database.initialiser_db()
        
        self.root = tk.Tk()
        self.root.title("Système de Régulation Routière - Thiès")
        self.root.geometry("1200x850")
        
        self.gestionnaire_scenarios = GestionnaireScenarios()
        self.scenario_nom = "Circulation normale"
        self.config = self.gestionnaire_scenarios.obtenir_scenario(self.scenario_nom)
        
        # Interface et Turtle
        self.gui = SimulationGUI(self.root, self)
        self.screen = self.gui.screen
        self.scene = SceneCarrefour(self.screen)
        self.scene.dessiner_tout() 
        
        # États
        self.running = False
        self.voitures = []
        self.compteur_cycle = 0
        self.id_counter = 0 
        
        # --- FEUX BIEN ESPACÉS DES ROUTES ---
        self.f_ns = [
    FeuGraphique(self.screen, 130, -230, "V"),   # Sud
    FeuGraphique(self.screen,  -160, 150, "V")   # Nord
]

        self.f_eo = [
    FeuGraphique(self.screen, -220, -170, "H"), # Ouest
    FeuGraphique(self.screen, 130, 140, "H")    # Est
]

        



        
        self.etat_ns, self.etat_eo = "VERT", "ROUGE"
        
        TrafficLogger.log("SYSTEME", "Démarrage", "-", self.scenario_nom)
        self.update_simulation()
        self.root.mainloop()

    def demarrer(self):
        self.running = True
        TrafficLogger.log("BOUTON", "Play", self.etat_ns, self.scenario_nom)

    def pauser(self):
        self.running = False
        TrafficLogger.log("BOUTON", "Pause", self.etat_ns, self.scenario_nom)

    def stop_simulation(self):
        """Arrête la simulation et nettoie la scène (Exigence Prof)."""
        self.running = False
        for v in self.voitures:
            v.hideturtle()
        self.voitures.clear()
        TrafficLogger.log("BOUTON", "Stop", "N/A", self.scenario_nom)
        self.screen.update()

    def reinitialiser(self):
        self.stop_simulation()
        self.compteur_cycle = 0
        self.etat_ns, self.etat_eo = "VERT", "ROUGE"
        for f in self.f_ns: f.afficher_etat("VERT")
        for f in self.f_eo: f.afficher_etat("ROUGE")
        self.screen.update()
        TrafficLogger.log("BOUTON", "Reset", "VERT/ROUGE", self.scenario_nom)

    def changer_scenario(self, nom):
        self.scenario_nom = nom
        self.config = self.gestionnaire_scenarios.obtenir_scenario(nom)
        self.compteur_cycle = 0 
        TrafficLogger.log("SCENARIO", f"Passage en: {nom}", self.etat_ns, nom)

    def basculer_feu(self, voie):
        """Logique de contrôle manuel : force la priorité sur une voie."""
        if self.scenario_nom == "Mode manuel":
            if voie == 1: # Priorité Nord-Sud
                self.etat_ns, self.etat_eo = "VERT", "ROUGE"
            else: # Priorité Est-Ouest
                self.etat_ns, self.etat_eo = "ROUGE", "VERT"
            
            TrafficLogger.log("MANUEL", f"Bascule Voie {voie}", self.etat_ns, self.scenario_nom)
            for f in self.f_ns: f.afficher_etat(self.etat_ns)
            for f in self.f_eo: f.afficher_etat(self.etat_eo)
            self.screen.update()

    def update_simulation(self):
        if self.running:
            self.compteur_cycle += 1
            
            # 1. Gestion des Feux selon Scénario
            if self.scenario_nom == "Mode nuit":
                if (self.compteur_cycle // 15) % 2 == 0:
                    self.etat_ns, self.etat_eo = "ORANGE", "ORANGE"
                else:
                    self.etat_ns, self.etat_eo = "OFF", "OFF"
            
            elif self.scenario_nom != "Mode manuel":
                c = self.config
                total = (c.duree_vert + c.duree_orange) * 2
                t = self.compteur_cycle % total
                if t < c.duree_vert: self.etat_ns, self.etat_eo = "VERT", "ROUGE"
                elif t < c.duree_vert + c.duree_orange: self.etat_ns, self.etat_eo = "ORANGE", "ROUGE"
                elif t < 2*c.duree_vert + c.duree_orange: self.etat_ns, self.etat_eo = "ROUGE", "VERT"
                else: self.etat_ns, self.etat_eo = "ROUGE", "ORANGE"

            # Mise à jour graphique des feux
            for f in self.f_ns: f.afficher_etat(self.etat_ns)
            for f in self.f_eo: f.afficher_etat(self.etat_eo)

            # 2. Gestion des Voitures
            if random.random() < self.config.frequence_apparition:
                self.id_counter += 1
                dir = random.choice([90, 270, 0, 180])
                dest = random.choice(["tout_droit", "gauche", "droite"])
                pos_map = {90: (55, -450), 270: (-55, 450), 0: (-450, -55), 180: (450, 55)}
                v = Voiture(self.screen, self.id_counter, pos_map[dir], dir, dest)
                v.vitesse_max = self.config.vitesse_vehicule
                self.voitures.append(v)

            for v in self.voitures[:]:
                feu_v = self.etat_ns if v.heading() in [90, 270] else self.etat_eo
                if self.scenario_nom == "Mode nuit": feu_v = "ORANGE"
                
                v.avancer(feu_v, self.voitures)
                
                # Sortie de scène
                if abs(v.xcor()) > 550 or abs(v.ycor()) > 550:
                    v.hideturtle()
                    self.voitures.remove(v)

        self.screen.update()
        self.root.after(30, self.update_simulation)

if __name__ == "__main__":
    SimulationManager()