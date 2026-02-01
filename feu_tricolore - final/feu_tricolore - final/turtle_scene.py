
import turtle

class FeuGraphique:
    def __init__(self, screen, x, y, orientation="V"):
        self.t = turtle.RawTurtle(screen)
        self.t.speed(0)
        self.t.hideturtle()
        self.t.penup()
        self.x, self.y = x, y
        self.orientation = orientation

    def afficher_etat(self, etat):
        self.t.clear()
        # Dessin boîtier
        self.t.goto(self.x, self.y)
        self.t.setheading(0)
        self.t.color("#2c3e50")
        self.t.begin_fill()
        l, h = (30, 85) if self.orientation == "V" else (85, 30)
        for _ in range(2):
            self.t.forward(l); self.t.left(90)
            self.t.forward(h); self.t.left(90)
        self.t.end_fill()

        # Dessin cercles
        ordre = ["ROUGE", "ORANGE", "VERT"]
        codes = {"ROUGE": "#e74c3c", "ORANGE": "#f1c40f", "VERT": "#2ecc71"}
        
        for i, nom in enumerate(ordre):
            self.t.penup()
            if self.orientation == "V":
                self.t.goto(self.x + 15, self.y + 60 - (i * 25))
            else:
                self.t.goto(self.x + 15 + (i * 25), self.y + 7)
            
            # Gestion du clignotement : si etat est "OFF" ou n'est pas la couleur actuelle
            couleur = codes[nom] if etat == nom else "#34495e"
            self.t.color(couleur)
            self.t.begin_fill()
            self.t.circle(8)
            self.t.end_fill()

class SceneCarrefour:
    def __init__(self, screen):
        self.t = turtle.RawTurtle(screen)
        self.t.hideturtle()
        self.t.speed(0)
        self.screen = screen

    def enregistrer_formes(self):
        # Voiture Réelle (Berline avec phares et vitres)
        berline = turtle.Shape("compound")
        berline.addcomponent([(-12,-20), (12,-20), (12,20), (-12,20)], "#34495e", "black") # Corps
        berline.addcomponent([(-10,5), (10,5), (8,15), (-8,15)], "#add8e6", "black") # Pare-brise
        berline.addcomponent([(-10,-15), (10,-15), (9,-8), (-9,-8)], "#add8e6", "black") # Arrière
        berline.addcomponent([(-11,18), (-7,18), (-7,20), (-11,20)], "yellow", "white") # Phare G
        berline.addcomponent([(7,18), (11,18), (11,20), (7,20)], "yellow", "white") # Phare D
        self.screen.register_shape("berline", berline)

        # Citadine
        citadine = turtle.Shape("compound")
        citadine.addcomponent([(-10,-15), (10,-15), (10,15), (-10,15)], "#c0392b", "black")
        citadine.addcomponent([(-8,2), (8,2), (7,10), (-7,10)], "#add8e6", "black")
        self.screen.register_shape("citadine", citadine)

        # Camion
        camion = turtle.Shape("compound")
        camion.addcomponent([(-14,-30), (14,-30), (14,5), (-14,5)], "white", "gray") # Remorque
        camion.addcomponent([(-14,6), (14,6), (14,18), (-14,18)], "blue", "black") # Cabine
        self.screen.register_shape("camion", camion)

    def dessiner_tout(self):
        self.screen.tracer(0)
        self.enregistrer_formes()
        self.rect(-600, -600, 1200, 1200, "#27ae60") # Gazon
        self.rect(-600, -125, 1200, 250, "#95a5a6") # Trottoirs
        self.rect(-600, -110, 1200, 220, "#34495e") # Route H
        self.rect(-110, -600, 220, 1200, "#34495e") # Route V
        self.dessiner_lignes()
        self.dessiner_zebrures()
        self.screen.update()

    def rect(self, x, y, l, h, coul):
        self.t.penup(); self.t.goto(x, y); self.t.setheading(0)
        self.t.color(coul); self.t.begin_fill()
        for _ in range(2): self.t.forward(l); self.t.left(90); self.t.forward(h); self.t.left(90)
        self.t.end_fill()

    def dessiner_lignes(self):
        self.t.color("white"); self.t.pensize(2)
        for x in range(-600, 600, 40):
            if abs(x) > 110: self.t.penup(); self.t.goto(x, 0); self.t.pendown(); self.t.forward(20)
        self.t.setheading(90)
        for y in range(-600, 600, 40):
            if abs(y) > 110: self.t.penup(); self.t.goto(0, y); self.t.pendown(); self.t.forward(20)

    def dessiner_zebrures(self):
        pos = [(-110, 130, "H"), (-110, -185, "H"), (-185, -110, "V"), (130, -110, "V")]
        for x, y, s in pos:
            for i in range(6):
                if s == "H": self.rect(x + (i*40), y, 20, 55, "white")
                else: self.rect(x, y + (i*40), 55, 20, "white")

