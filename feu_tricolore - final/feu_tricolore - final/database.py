
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'journal_circulation.db')

# Variable globale pour que TOUS les fichiers utilisent la même base
connexion_partagee = None

def initialiser_db():
    global connexion_partagee
    try:
        # Tentative sur disque
        connexion_partagee = sqlite3.connect(DB_PATH, check_same_thread=False)
        print(f"✅ Base de données sur disque prête.")
    except Exception:
        # Secours mémoire vive (obligatoire si erreur de droits)
        print("⚠️ Droits Windows refusés : Mode mémoire activé.")
        connexion_partagee = sqlite3.connect(':memory:', check_same_thread=False)
    
    cursor = connexion_partagee.cursor()
    # Structure exacte demandée à la page 5 du projet [cite: 127]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            type_action TEXT,
            action TEXT,
            etat_feu TEXT,
            scenario TEXT,
            id_voiture TEXT,
            position_x REAL,
            position_y REAL,
            vitesse REAL
        )
    ''')
    connexion_partagee.commit()

def recuperer_tous_les_logs():
    if connexion_partagee:
        cursor = connexion_partagee.cursor()
        cursor.execute("SELECT * FROM logs ORDER BY id DESC")
        return cursor.fetchall()
    return []