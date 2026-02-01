import turtle
import random

class Voiture(turtle.RawTurtle):
    def __init__(self, screen, id_v, pos, head, destination):
        # On initialise la voiture avec une forme de base
        super().__init__(screen) 
        self.id_v = id_v
        self.destination = destination # "tout_droit", "gauche", "droite"
        
        self.penup()
        self.speed(0)
        
        # Attribution d'un modèle enregistré dans SceneCarrefour
        self.modele = random.choice(["citadine", "berline", "camion"])
        self.shape(self.modele)
        self.color(random.choice(["#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#ffffff"]))
        
        # Placement
        self.goto(pos)
        self.setheading(head)
        self.vitesse_max = 3.5
        self.angle_restant = 0 
        self.a_tourne = False
        self.engagement_valide = False

    def avancer(self, etat_feu, liste_voitures):
        vitesse_voulue = self.vitesse_max
        dist_centre = self.distance(0, 0)

        # 1. ANTI-COLLISION
        for autre in liste_voitures:
            if autre != self and self.distance(autre) < 75:
                angle_vers = self.towards(autre)
                diff = abs(self.heading() - angle_vers) % 360
                if diff > 180: diff = 360 - diff
                if diff < 45: # Si une voiture est juste devant
                    vitesse_voulue = 0

        # 2. GESTION DES FEUX
        if not self.engagement_valide:
            # Ligne d'arrêt entre 150 et 230 pixels du centre
            if 150 < dist_centre < 230:
                if etat_feu == "ROUGE":
                    vitesse_voulue = 0
                elif etat_feu == "ORANGE":
                    vitesse_voulue = self.vitesse_max * 0.4
            elif dist_centre <= 150:
                self.engagement_valide = True

        # 3. LOGIQUE DE VIRAGE (Gauche et Droite)
        if not self.a_tourne and self.angle_restant == 0 and vitesse_voulue > 0:
            if self.destination == "gauche" and dist_centre < 40:
                self.angle_restant = 90
                self.a_tourne = True
            elif self.destination == "droite" and dist_centre < 85:
                self.angle_restant = -90
                self.a_tourne = True

        # Animation de la rotation
        if self.angle_restant != 0 and vitesse_voulue > 0:
            step = 10 
            if self.angle_restant > 0:
                self.left(step)
                self.angle_restant -= step
            else:
                self.right(step)
                self.angle_restant += step

        self.forward(vitesse_voulue)



