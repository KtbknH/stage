import pandas as pd
from .database import get_connection

def get_all_stats(date):
    """
    Récupère toutes les statistiques de la bASe de données.

    Returns:
        pd.DataFrame: Un DataFrame contenant toutes les statistiques.
    """
    conn = get_connection()
    query = """
        SELECT 
            (Rechercher_de_l_information) AS "1.1", 
            (Evaluer_l_information_et_ses_sources) AS "1.2",
            (Organiser_et_classer_l_information) AS "1.3", 
            (Interagir_avec_les_outils_numeriques) AS "2.1", 
            (Partager_et_publier_des_informations) AS "2.2", 
            (Collaborer_en_ligne) AS "2.3",
            (Participer_aux_reseaux_sociaux) AS "2.4", 
            (Developper_des_documents_textuels) AS "3.1", 
            (Creer_des_contenus_multimedias) AS "3.2",
            (Programmer) AS "3.3", 
            (Realiser_des_projets_techniques) AS "3.4", 
            (Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
            (Securiser_les_equipements_et_les_services) AS "4.2", 
            (Proteger_la_sante_et_le_bien_etre) AS "4.3", 
            (Resoudre_des_problemes_techniques) AS "5.1" ,
            (Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"     
        FROM stats WHERE AnneeUniversitaire  LIKE ?
        """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_stats_by_filiere(filiere , date):
    """
    Récupère les statistiques par filière.

    Args:
        filiere (str): Le nom de la filière.

    Returns:
        pd.DataFrame: Un DataFrame contenant les statistiques de la filière spécifiée.
    """
    conn = get_connection()
    query = f"""
        SELECT
            (Rechercher_de_l_information) AS "1.1", 
            (Evaluer_l_information_et_ses_sources) AS "1.2",
            (Organiser_et_classer_l_information) AS "1.3", 
            (Interagir_avec_les_outils_numeriques) AS "2.1", 
            (Partager_et_publier_des_informations) AS "2.2", 
            (Collaborer_en_ligne) AS "2.3",
            (Participer_aux_reseaux_sociaux) AS "2.4", 
            (Developper_des_documents_textuels) AS "3.1", 
            (Creer_des_contenus_multimedias) AS "3.2",
            (Programmer) AS "3.3", 
            (Realiser_des_projets_techniques) AS "3.4", 
            (Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
            (Securiser_les_equipements_et_les_services) AS "4.2", 
            (Proteger_la_sante_et_le_bien_etre) AS "4.3", 
            (Resoudre_des_problemes_techniques) AS "5.1" ,
            (Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2" 
        FROM stats WHERE TRIM(LOWER(Filiere)) = TRIM(LOWER(?)) AND AnneeUniversitaire  LIKE ?
        """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(filiere,like_pattern,))
    conn.close()
    return df

def get_count_by_filiere(date):
    """
    Compte le nombre d'étudiants par filière.

    Returns:
        pd.DataFrame: Un DataFrame contenant le nombre d'étudiants par filière.
    """
    conn = get_connection()
    query = "SELECT Filiere, COUNT(*) AS NombreEtudiants FROM stats GROUP BY Filiere HAVING AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_count_by_etudiant(date):
    """
    Compte le nombre d'étudiants.

    Returns:
        int: Le nombre total d'étudiants.
    """
    conn = get_connection()
    query = "SELECT COUNT(NumeroEtudiant) AS NombreEtudiants FROM stats WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))

    conn.close()
    return df

def get_min_score_by_filiere(date):
    """
    Récupère le score minimum par filière.

    Returns:
        pd.DataFrame: Un DataFrame contenant le score minimum par filière.
    """
    conn = get_connection()
    query = "SELECT Filiere, MIN(ScorePix) AS ScoreMin FROM stats GROUP BY Filiere HAVING AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_max_score_by_filiere(date):
    """
    Récupère le score maximum par filière.

    Returns:
        pd.DataFrame: Un DataFrame contenant le score maximum par filière.
    """
    conn = get_connection()
    query = "SELECT Filiere, MAX(ScorePix) AS ScoreMax FROM stats GROUP BY Filiere HAVING AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_average_score_by_filiere(date):
    """
    Récupère le score moyen par filière.

    Returns:
        pd.DataFrame: Un DataFrame contenant le score moyen par filière.
    """
    conn = get_connection()
    query = "SELECT Filiere, AVG(ScorePix) AS ScoreMoyen FROM stats GROUP BY Filiere HAVING AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_average_by_competence(date):
    """
    Récupère la moyenne des scores par compétence.

    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par compétence.
    """
    conn = get_connection()
    query = """
            SELECT 
            AVG(Rechercher_de_l_information) AS "1.1", 
            AVG(Evaluer_l_information_et_ses_sources) AS "1.2",
            AVG(Organiser_et_classer_l_information) AS "1.3", 
            AVG(Interagir_avec_les_outils_numeriques) AS "2.1", 
            AVG(Partager_et_publier_des_informations) AS "2.2", 
            AVG(Collaborer_en_ligne) AS "2.3",
            AVG(Participer_aux_reseaux_sociaux) AS "2.4", 
            AVG(Developper_des_documents_textuels) AS "3.1", 
            AVG(Creer_des_contenus_multimedias) AS "3.2",
            AVG(Programmer) AS "3.3", 
            AVG(Realiser_des_projets_techniques) AS "3.4", 
            AVG(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
            AVG(Securiser_les_equipements_et_les_services) AS "4.2", 
            AVG(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
            AVG(Resoudre_des_problemes_techniques) AS "5.1" ,
            AVG(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
            FROM stats WHERE AnneeUniversitaire LIKE ?
            """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_average_by_competence_by_filiere(date):
    """
    Récupère la moyenne des scores par compétence et par filière.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par compétence et par filière.
    """
    conn = get_connection()
    query = """
            SELECT Filiere, 
            AVG(Rechercher_de_l_information) AS "1.1", 
            AVG(Evaluer_l_information_et_ses_sources) AS "1.2",
            AVG(Organiser_et_classer_l_information) AS "1.3", 
            AVG(Interagir_avec_les_outils_numeriques) AS "2.1", 
            AVG(Partager_et_publier_des_informations) AS "2.2", 
            AVG(Collaborer_en_ligne) AS "2.3",
            AVG(Participer_aux_reseaux_sociaux) AS "2.4", 
            AVG(Developper_des_documents_textuels) AS "3.1", 
            AVG(Creer_des_contenus_multimedias) AS "3.2",
            AVG(Programmer) AS "3.3", 
            AVG(Realiser_des_projets_techniques) AS "3.4", 
            AVG(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
            AVG(Securiser_les_equipements_et_les_services) AS "4.2", 
            AVG(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
            AVG(Resoudre_des_problemes_techniques) AS "5.1",
            AVG(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
            FROM stats GROUP BY Filiere HAVING AnneeUniversitaire LIKE ?
            """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn , params=(like_pattern,))
    conn.close()
    return df

def get_global_summary(date):
    """
    Récupère un résumé global des statistiques.
    Returns:
        dict: Un dictionnaire contenant le nombre total d'étudiants, la moyenne, le minimum et le maximum des scores.
    """

    conn = get_connection()
    query = """
    SELECT 
        COUNT(*) AS TotalEtudiants,
        AVG(ScorePix) AS ScoreMoyen,
        MIN(ScorePix) AS ScoreMin,
        MAX(ScorePix) AS ScoreMax
    FROM stats WHERE AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df.iloc[0].to_dict()


def get_competence_filiere_long(date):
    """
    Récupère la moyenne des scores par compétence et par filière sous forme longue.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par compétence et par filière sous forme longue.
    """
    df = get_average_by_competence_by_filiere(date)
    return df.melt(id_vars=["Filiere"], var_name="competence", value_name="moyenne")


def get_resume_par_filiere(date):
    """
    Récupère un résumé par filière.
    Returns:
        pd.DataFrame: Un DataFrame contenant le résumé par filière.
    """
    conn = get_connection()
    query = """
    SELECT Filiere, COUNT(*) AS Etudiants, 
           AVG(ScorePix) AS ScoreMoyen, 
           MIN(ScorePix) AS ScoreMin,
           MAX(ScorePix) AS ScoreMax
    FROM stats
    GROUP BY Filiere
    HAVING AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn , params=(like_pattern,))
    conn.close()
    return df

def get_average_by_competence_by_composante(filiere , date):
    """
    Récupère la moyenne des scores par compétence et par composante.
    Args:
        filiere (str): Le nom de la filière.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par compétence et par composante.
    """
    conn = get_connection()
    query = f"""
    SELECT AVG(Rechercher_de_l_information) AS "1.1", 
           AVG(Evaluer_l_information_et_ses_sources) AS "1.2",
           AVG(Organiser_et_classer_l_information) AS "1.3", 
           AVG(Interagir_avec_les_outils_numeriques) AS "2.1", 
           AVG(Partager_et_publier_des_informations) AS "2.2", 
           AVG(Collaborer_en_ligne) AS "2.3", 
           AVG(Participer_aux_reseaux_sociaux) AS "2.4", 
           AVG(Developper_des_documents_textuels) AS "3.1", 
           AVG(Creer_des_contenus_multimedias) AS "3.2",
           AVG(Programmer) AS "3.3", 
           AVG(Realiser_des_projets_techniques) AS "3.4", 
           AVG(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
           AVG(Securiser_les_equipements_et_les_services) AS "4.2", 
           AVG(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
           AVG(Resoudre_des_problemes_techniques) AS "5.1",
           AVG(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
    FROM stats WHERE TRIM(LOWER(Filiere)) = TRIM(LOWER(?)) AND AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn , params=(filiere, like_pattern,))
    conn.close()
    return df

def get_min_by_competence(date):
    """
    Récupère le score minimum par compétence.
    Returns:
        pd.DataFrame: Un DataFrame contenant le score minimum par compétence.
    """
    conn = get_connection()
    query = """
    SELECT 
        MIN(Rechercher_de_l_information) AS "1.1", 
        MIN(Evaluer_l_information_et_ses_sources) AS "1.2",
        MIN(Organiser_et_classer_l_information) AS "1.3", 
        MIN(Interagir_avec_les_outils_numeriques) AS "2.1", 
        MIN(Partager_et_publier_des_informations) AS "2.2", 
        MIN(Collaborer_en_ligne) AS "2.3", 
        MIN(Participer_aux_reseaux_sociaux) AS "2.4", 
        MIN(Developper_des_documents_textuels) AS "3.1", 
        MIN(Creer_des_contenus_multimedias) AS "3.2",
        MIN(Programmer) AS "3.3", 
        MIN(Realiser_des_projets_techniques) AS "3.4", 
        MIN(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
        MIN(Securiser_les_equipements_et_les_services) AS "4.2", 
        MIN(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
        MIN(Resoudre_des_problemes_techniques) AS "5.1", 
        MIN(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
    FROM stats WHERE AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df
def get_max_by_competence(date):
    """
    Récupère le score maximum par compétence.
    Returns:
        pd.DataFrame: Un DataFrame contenant le score maximum par compétence.
    """
    conn = get_connection()
    query = """
    SELECT 
        MAX(Rechercher_de_l_information) AS "1.1", 
        MAX(Evaluer_l_information_et_ses_sources) AS "1.2",
        MAX(Organiser_et_classer_l_information) AS "1.3", 
        MAX(Interagir_avec_les_outils_numeriques) AS "2.1", 
        MAX(Partager_et_publier_des_informations) AS "2.2", 
        MAX(Collaborer_en_ligne) AS "2.3", 
        MAX(Participer_aux_reseaux_sociaux) AS "2.4", 
        MAX(Developper_des_documents_textuels) AS "3.1", 
        MAX(Creer_des_contenus_multimedias) AS "3.2",
        MAX(Programmer) AS "3.3", 
        MAX(Realiser_des_projets_techniques) AS "3.4", 
        MAX(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
        MAX(Securiser_les_equipements_et_les_services) AS "4.2", 
        MAX(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
        MAX(Resoudre_des_problemes_techniques) AS "5.1",
        MAX(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
    FROM stats WHERE AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df


def get_history_session(date):
    """
    Récupère l'historique des sessions pour une date ou année donnée.
    Args:
        date (str): La date ou l'année au format 'YYYY' ou 'YYYY-MM' ou 'YYYY-MM-DD'.
    Returns:
        pd.DataFrame: Un DataFrame contenant l'historique des sessions pour la date spécifiée.
    """
    conn = get_connection()
    query = "SELECT Session, DatePassage FROM stats WHERE AnneeUniversitaire  LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df


def get_average_by_histogram_by_filiere(date):
    """
    Récupère la moyenne des scores par histogramme et par filière pour une date donnée.
    Args:
        date (str): La date de la session au format 'YYYY-MM-DD'.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par histogramme et par filière pour la date spécifiée.
    """
    conn = get_connection()
    query = f"""
    SELECT AVG(ScorePix) AS ScoreMoyen, Filiere
    FROM stats
    WHERE AnneeUnivertaire LIKE ?
    GROUP BY Filiere
    """
    like_pattern = f"%{date}%"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df
def get_average_by_histogram_by_competence(date):
    """
    Récupère la moyenne des scores par histogramme et par compétence pour une date donnée.
    Args:
        date (str): La date de la session au format 'YYYY-MM-DD'.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par histogramme et par compétence pour la date spécifiée.
    """
    conn = get_connection()
    query = f"""
    SELECT AVG(Rechercher_de_l_information) AS "1.1", 
           AVG(Evaluer_l_information_et_ses_sources) AS "1.2",
           AVG(Organiser_et_classer_l_information) AS "1.3", 
           AVG(Interagir_avec_les_outils_numeriques) AS "2.1", 
           AVG(Partager_et_publier_des_informations) AS "2.2", 
           AVG(Collaborer_en_ligne) AS "2.3", 
           AVG(Participer_aux_reseaux_sociaux) AS "2.4", 
           AVG(Developper_des_documents_textuels) AS "3.1", 
           AVG(Creer_des_contenus_multimedias) AS "3.2",
           AVG(Programmer) AS "3.3", 
           AVG(Realiser_des_projets_techniques) AS "3.4", 
           AVG(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
           AVG(Securiser_les_equipements_et_les_services) AS "4.2", 
           AVG(Proteger_la_sante_et_le_bien_etre) AS "4.3", 
           AVG(Resoudre_des_problemes_techniques) AS "5.1",
           AVG(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
    FROM stats
    WHERE AnneeUniversitaire LIKE ? 
    """
    like_pattern = f"%{date}%"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_filiere(date):
    """
    Récupère la liste des filières.
    Returns:
        pd.DataFrame: Un DataFrame contenant la liste des filières.
    """
    conn = get_connection()
    query = "SELECT DISTINCT Filiere FROM stats WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_scorePix_by_filiere(filiere , date):
    """
    Récupère le score Pix par filière (insensible à la casse et aux espaces).
    """
    conn = get_connection()
    filiere = filiere.strip()  # supprime les espaces
    query = """
        SELECT NumeroEtudiant, ScorePix 
        FROM stats 
        WHERE TRIM(LOWER(Filiere)) = TRIM(LOWER(?)) AND AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(filiere, like_pattern,))
    conn.close()
    return df


def get_view_AI(date):
    """
    Récupère les données de la vue AI.
    Returns:
        pd.DataFrame: Un DataFrame contenant les données de la vue AI.
    """
    conn = get_connection()
    query = "SELECT * FROM AI WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_view_LSH(date):
    """
    Récupère les données de la vue LSH.
    Returns:
        pd.DataFrame: Un DataFrame contenant les données de la vue LSH.
    """
    conn = get_connection()
    query = "SELECT * FROM LSH WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_view_ST(date):
    """
    Récupère les données de la vue SCIENCES.
    Returns:
        pd.DataFrame: Un DataFrame contenant les données de la vue SCIENCES.
    """
    conn = get_connection()
    query = "SELECT * FROM ST WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_view_ISEL(date):
    """
    Récupère les données de la vue ISEL.
    Returns:
        pd.DataFrame: Un DataFrame contenant les données de la vue ISEL.
    """
    conn = get_connection()
    query = "SELECT * FROM ISEL WHERE AnneeUniversitaire LIKE ?"
    like_pattern = f"%{date}"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_score_distribution_by_competence(date):
    """
    Récupère la répartition des scores (1-8) pour chaque compétence
    Returns:
        pd.DataFrame: DataFrame avec Filiere, Competence, et colonnes Score1 à Score8
    """
    competences = [
        'Rechercher_de_l_information',
        'Evaluer_l_information_et_ses_sources',
        'Organiser_et_classer_l_information',
        'Interagir_avec_les_outils_numeriques',
        'Partager_et_publier_des_informations',
        'Collaborer_en_ligne',
        'Participer_aux_reseaux_sociaux',
        'Developper_des_documents_textuels',
        'Creer_des_contenus_multimedias',
        'Programmer',
        'Realiser_des_projets_techniques',
        'Proteger_les_donnees_personnelles_et_la_vie_privee',
        'Securiser_les_equipements_et_les_services',
        'Proteger_la_sante_et_le_bien_etre',
        'Resoudre_des_problemes_techniques',
        'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins'
    ]

    competences_name = {
        'Rechercher_de_l_information': '1.1',
        'Evaluer_l_information_et_ses_sources': '1.2',
        'Organiser_et_classer_l_information': '1.3',
        'Interagir_avec_les_outils_numeriques': '2.1',
        'Partager_et_publier_des_informations': '2.2',
        'Collaborer_en_ligne': '2.3',
        'Participer_aux_reseaux_sociaux': '2.4',
        'Developper_des_documents_textuels': '3.1',
        'Creer_des_contenus_multimedias': '3.2',
        'Programmer': '3.3',
        'Realiser_des_projets_techniques': '3.4',
        'Proteger_les_donnees_personnelles_et_la_vie_privee': '4.1',
        'Securiser_les_equipements_et_les_services': '4.2',
        'Proteger_la_sante_et_le_bien_etre': '4.3',
        'Resoudre_des_problemes_techniques': '5.1',
        'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins': '5.2'
    }
    
    conn = get_connection()
    dfs = []
    
    for competence in competences:
        query = f"""
        SELECT Filiere,
            SUM(CASE WHEN {competence} = 1 THEN 1 ELSE 0 END) AS Score1,
            SUM(CASE WHEN {competence} = 2 THEN 1 ELSE 0 END) AS Score2,
            SUM(CASE WHEN {competence} = 3 THEN 1 ELSE 0 END) AS Score3,
            SUM(CASE WHEN {competence} = 4 THEN 1 ELSE 0 END) AS Score4,
            SUM(CASE WHEN {competence} = 5 THEN 1 ELSE 0 END) AS Score5,
            SUM(CASE WHEN {competence} = 6 THEN 1 ELSE 0 END) AS Score6,
            SUM(CASE WHEN {competence} = 7 THEN 1 ELSE 0 END) AS Score7,
            SUM(CASE WHEN {competence} = 8 THEN 1 ELSE 0 END) AS Score8
        FROM stats
        GROUP BY Filiere 
        HAVING AnneeUniversitaire LIKE ?
        """
        df = pd.read_sql(query, conn, params=(f"%{date}",))
        competence_display_name = competences_name.get(competence, competence)
        df['Competence'] = competence_display_name      
        dfs.append(df)
    
    conn.close()
    return pd.concat(dfs)

def get_average_by_competence_by_view(date, view):
    """
    Récupère la moyenne des scores par compétence pour la vue spécifiée.
    Args:
        date (str): La date de la session au format 'YYYY-MM-DD'.
        view (str): Le nom de la vue/table à interroger.
    Returns:
        pd.DataFrame: Un DataFrame contenant la moyenne des scores par compétence pour la vue spécifiée.
    """
    conn = get_connection()
    query = f"""
    SELECT
        AVG(Rechercher_de_l_information) AS "1.1",
        AVG(Evaluer_l_information_et_ses_sources) AS "1.2",
        AVG(Organiser_et_classer_l_information) AS "1.3",
        AVG(Interagir_avec_les_outils_numeriques) AS "2.1",
        AVG(Partager_et_publier_des_informations) AS "2.2",
        AVG(Collaborer_en_ligne) AS "2.3",
        AVG(Participer_aux_reseaux_sociaux) AS "2.4",
        AVG(Developper_des_documents_textuels) AS "3.1",
        AVG(Creer_des_contenus_multimedias) AS "3.2",
        AVG(Programmer) AS "3.3",
        AVG(Realiser_des_projets_techniques) AS "3.4",
        AVG(Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1",
        AVG(Securiser_les_equipements_et_les_services) AS "4.2",
        AVG(Proteger_la_sante_et_le_bien_etre) AS "4.3",
        AVG(Resoudre_des_problemes_techniques) AS "5.1",
        AVG(Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2"
    FROM {view.strip()}
    WHERE AnneeUniversitaire LIKE ?
    """
    like_pattern = f"%{date}%"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_all_stats_by_view(date, view):
    """
    Récupère toutes les statistiques de la vue spécifiée.
    Args:
        date (str): La date de la session au format 'YYYY-MM-DD'.
        view (str): Le nom de la vue/table à interroger.
    Returns:
        pd.DataFrame: Un DataFrame contenant toutes les statistiques de la vue spécifiée.
    """
    conn = get_connection()
    query = f"""
        SELECT             
            (Rechercher_de_l_information) AS "1.1", 
            (Evaluer_l_information_et_ses_sources) AS "1.2",
            (Organiser_et_classer_l_information) AS "1.3", 
            (Interagir_avec_les_outils_numeriques) AS "2.1", 
            (Partager_et_publier_des_informations) AS "2.2", 
            (Collaborer_en_ligne) AS "2.3",
            (Participer_aux_reseaux_sociaux) AS "2.4", 
            (Developper_des_documents_textuels) AS "3.1", 
            (Creer_des_contenus_multimedias) AS "3.2",
            (Programmer) AS "3.3", 
            (Realiser_des_projets_techniques) AS "3.4", 
            (Proteger_les_donnees_personnelles_et_la_vie_privee) AS "4.1", 
            (Securiser_les_equipements_et_les_services) AS "4.2", 
            (Proteger_la_sante_et_le_bien_etre) AS "4.3", 
            (Resoudre_des_problemes_techniques) AS "5.1" ,
            (Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins) AS "5.2" 
        FROM {view.strip()} WHERE AnneeUniversitaire LIKE ?"""
    like_pattern = f"%{date}%"
    df = pd.read_sql(query, conn, params=(like_pattern,))
    conn.close()
    return df

def get_score_distribution_by_competence_view(date, view):
    """
    Récupère la répartition des scores (1-8) pour chaque compétence
    Returns:
        pd.DataFrame: DataFrame avec Filiere, Competence, et colonnes Score1 à Score8
    """
    competences = [
        'Rechercher_de_l_information',
        'Evaluer_l_information_et_ses_sources',
        'Organiser_et_classer_l_information',
        'Interagir_avec_les_outils_numeriques',
        'Partager_et_publier_des_informations',
        'Collaborer_en_ligne',
        'Participer_aux_reseaux_sociaux',
        'Developper_des_documents_textuels',
        'Creer_des_contenus_multimedias',
        'Programmer',
        'Realiser_des_projets_techniques',
        'Proteger_les_donnees_personnelles_et_la_vie_privee',
        'Securiser_les_equipements_et_les_services',
        'Proteger_la_sante_et_le_bien_etre',
        'Resoudre_des_problemes_techniques',
        'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins'
    ]

    competences_name = {
        'Rechercher_de_l_information': '1.1',
        'Evaluer_l_information_et_ses_sources': '1.2',
        'Organiser_et_classer_l_information': '1.3',
        'Interagir_avec_les_outils_numeriques': '2.1',
        'Partager_et_publier_des_informations': '2.2',
        'Collaborer_en_ligne': '2.3',
        'Participer_aux_reseaux_sociaux': '2.4',
        'Developper_des_documents_textuels': '3.1',
        'Creer_des_contenus_multimedias': '3.2',
        'Programmer': '3.3',
        'Realiser_des_projets_techniques': '3.4',
        'Proteger_les_donnees_personnelles_et_la_vie_privee': '4.1',
        'Securiser_les_equipements_et_les_services': '4.2',
        'Proteger_la_sante_et_le_bien_etre': '4.3',
        'Resoudre_des_problemes_techniques': '5.1',
        'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins': '5.2'
    }
    
    conn = get_connection()
    dfs = []
    
    for competence in competences:
        query = f"""
        SELECT Filiere,
            SUM(CASE WHEN {competence} = 1 THEN 1 ELSE 0 END) AS Score1,
            SUM(CASE WHEN {competence} = 2 THEN 1 ELSE 0 END) AS Score2,
            SUM(CASE WHEN {competence} = 3 THEN 1 ELSE 0 END) AS Score3,
            SUM(CASE WHEN {competence} = 4 THEN 1 ELSE 0 END) AS Score4,
            SUM(CASE WHEN {competence} = 5 THEN 1 ELSE 0 END) AS Score5,
            SUM(CASE WHEN {competence} = 6 THEN 1 ELSE 0 END) AS Score6,
            SUM(CASE WHEN {competence} = 7 THEN 1 ELSE 0 END) AS Score7,
            SUM(CASE WHEN {competence} = 8 THEN 1 ELSE 0 END) AS Score8
        FROM {view.strip()}
        WHERE AnneeUniversitaire LIKE ?
        GROUP BY Filiere 
        """
        df = pd.read_sql(query, conn, params=(f"%{date}",))
        competence_display_name = competences_name.get(competence, competence)
        df['Competence'] = competence_display_name      
        dfs.append(df)
    
    conn.close()
    return pd.concat(dfs)