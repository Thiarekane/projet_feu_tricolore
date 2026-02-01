
import database
from datetime import datetime

class TrafficLogger:
    @staticmethod
    def log(type_action, action, etat_feu, scenario, id_voiture=None, x=0.0, y=0.0, vitesse=0.0):
        try:
            if database.connexion_partagee:
                cursor = database.connexion_partagee.cursor()
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Insertion conforme aux exigences de journalisation [cite: 121, 127]
                cursor.execute('''
                    INSERT INTO logs (timestamp, type_action, action, etat_feu, scenario, 
                                     id_voiture, position_x, position_y, vitesse)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (timestamp, str(type_action), str(action), str(etat_feu), str(scenario), 
                      id_voiture, float(x), float(y), float(vitesse)))
                
                database.connexion_partagee.commit()
                # Affiche dans le terminal pour prouver que ça tourne [cite: 121]
                print(f"DEBUG LOG: {type_action} | {action} | {etat_feu}")
        except Exception as e:
            print(f"Erreur interne Logger : {e}")