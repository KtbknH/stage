import sqlite3


 
DB_FILE = 'database/data_pix.db' # Chemin vers le fichier de base de données SQLite


 
# Fonction permettant de me connecter à la base de données
def get_connection():
    return sqlite3.connect(DB_FILE)

# def get_connpgsql():
#     return psycopg2.connect(
#         host="",
#         database="",
#         user="",
#         password="",
#         port=""
#     )
 
# Fonction permettant de créer la table "images" si elle n'existe pas déjà
def create_table():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS stats (
        NumeroEtudiant INTEGER PRIMARY KEY,
        Nom TEXT,
        Prenom TEXT,
        Filiere TEXT,
        dateNaissance DATE,
        LieuNaissance TEXT,
        DatePassage DATE,
        AnneeUniversitaire TEXT,
        NumCertification INTEGER,
        ScorePix INTEGER,
        Session INTEGER,
        Statut TEXT,
        Rechercher_de_l_information INTEGER,
        Evaluer_l_information_et_ses_sources INTEGER,
        Organiser_et_classer_l_information INTEGER,
        Interagir_avec_les_outils_numeriques INTEGER,
        Partager_et_publier_des_informations INTEGER,
        Collaborer_en_ligne INTEGER,
        Participer_aux_reseaux_sociaux INTEGER,
        Developper_des_documents_textuels INTEGER,
        Creer_des_contenus_multimedias INTEGER,
        Programmer INTEGER,
        Realiser_des_projets_techniques INTEGER,
        Proteger_les_donnees_personnelles_et_la_vie_privee INTEGER,
        Securiser_les_equipements_et_les_services INTEGER,
        Proteger_la_sante_et_le_bien_etre INTEGER,
        Resoudre_des_problemes_techniques INTEGER,
        Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins INTEGER
    )
    ''')

    # Creation d'une vue pour les filières
    cursor.execute('''
    CREATE VIEW IF NOT EXISTS AI AS
    SELECT * FROM stats WHERE TRIM(Filiere) IN ('L3 - DROIT', 'L3 - DROIT - BILINGUE', 
                                          'L2 - A.E.S', 'L2 - ECO GEST - SANTE',
                                          'L2 - ECONOMIE GESTION', 'L2 - EGI-BILINGUE ANGLAIS', 'LPRO ASS TRANSP LOGIST')
    ''')


    cursor.execute('''
    CREATE VIEW IF NOT EXISTS LSH AS
    SELECT * FROM stats WHERE TRIM(Filiere) IN ('L1 - GEOGRAPHIE', 'L1 - HISTOIRE', 'L1 - LETTRES', 'L1 - SOCIOLOGIE')
    ''')

    cursor.execute('''
    CREATE VIEW IF NOT EXISTS ST AS
    SELECT * FROM stats WHERE TRIM(Filiere) IN ('DUPRES', 'DUPRESHE', 'L1 - CHIMIE - SC VIE', 'L1 - CSV OPTION SANTE', 'L1 - MIPSI')
    ''')

    cursor.execute('''
    CREATE VIEW IF NOT EXISTS ISEL AS
    SELECT * FROM stats WHERE TRIM(Filiere) IN ('INGENIEUR LOGISTIQUE 1')
    ''')

    connection.commit()
    connection.close()
    print("Table créer avec succès !")

def nettoyage():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.executescript('''
            DROP VIEW IF EXISTS AI;
            DROP VIEW IF EXISTS LSH;
            DROP VIEW IF EXISTS ST;
            DROP VIEW IF EXISTS ISEL;
            DROP TABLE IF EXISTS stats;
        ''')
        conn.commit()
        print("Vues et Table supprimées avec succès.")
        create_table()
    except sqlite3.OperationalError as e:
        print("Erreur SQL:", e)
    finally:
        conn.close()
