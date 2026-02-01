
import tkinter as tk
from tkinter import ttk
import turtle

class SimulationGUI:
    def __init__(self, root, manager):
        self.root = root
        self.manager = manager
        
        # --- Couleurs et Styles ---
        self.bg_color = "#2c3e50"
        self.panel_color = "#34495e"
        self.accent_color = "#1abc9c"
        self.text_color = "#ecf0f1"
        
        self.root.configure(bg=self.bg_color)
        
        # --- Barre Latérale ---
        self.sidebar = tk.Frame(root, bg=self.panel_color, width=250, padx=20, pady=20)
        self.sidebar.pack(side="left", fill="y", padx=5, pady=5)
        
        tk.Label(self.sidebar, text="THIÈS TRAFFIC", font=("Helvetica", 16, "bold"), 
                 bg=self.panel_color, fg=self.accent_color).pack(pady=(0, 20))
        
        # --- Section : Scénarios ---
        self.create_label(self.sidebar, "SCÉNARIOS")
        self.scenario_var = tk.StringVar(value="Circulation normale")
        scenarios = ["Circulation normale", "Heure de pointe", "Mode nuit", "Mode manuel"]
        
        self.combo = ttk.Combobox(self.sidebar, textvariable=self.scenario_var, values=scenarios, state="readonly")
        self.combo.pack(fill="x", pady=10)
        self.combo.bind("<<ComboboxSelected>>", lambda e: self.manager.changer_scenario(self.scenario_var.get()))
        
        # --- Section : Commandes (Mise à jour avec bouton STOP) ---
        self.create_label(self.sidebar, "COMMANDES")
        self.btn_play = self.create_button("Play / Démarrer", "#27ae60", self.manager.demarrer)
        self.btn_pause = self.create_button("Pause", "#f39c12", self.manager.pauser)
        self.btn_stop = self.create_button("Stop / Arrêt", "#c0392b", self.manager.stop_simulation)
        self.btn_reset = self.create_button("Réinitialiser", "#7f8c8d", self.manager.reinitialiser)
        
        # --- Section : Mode Manuel ---
        self.create_label(self.sidebar, "CONTRÔLE MANUEL")
        self.btn_m1 = self.create_button("Priorité Voie N/S", "#3498db", lambda: self.manager.basculer_feu(1))
        self.btn_m2 = self.create_button("Priorité Voie E/O", "#3498db", lambda: self.manager.basculer_feu(2))
        
        # --- Zone Simulation ---
        self.canvas_frame = tk.Frame(root, bg=self.accent_color, padx=3, pady=3)
        self.canvas_frame.pack(side="right", expand=True, fill="both", padx=10, pady=10)
        
        self.canvas = tk.Canvas(self.canvas_frame, width=800, height=800, highlightthickness=0)
        self.canvas.pack()
        
        self.screen = turtle.TurtleScreen(self.canvas)
        self.screen.bgcolor("white")
        self.screen.tracer(0)

    def create_label(self, parent, text):
        tk.Label(parent, text=text, font=("Helvetica", 9, "bold"), 
                 bg=self.panel_color, fg="#95a5a6").pack(anchor="w", pady=(15, 5))

    def create_button(self, text, color, command):
        btn = tk.Button(self.sidebar, text=text, command=command, bg=color, fg="white",
                        font=("Helvetica", 10, "bold"), relief="flat", cursor="hand2", pady=8)
        btn.pack(fill="x", pady=5)
        return btn