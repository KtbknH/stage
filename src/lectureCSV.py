import pandas as pd
import sqlite3

from .database import get_connection

def lecture_csv(csv_file):
    df = pd.read_csv(csv_file , sep=';')
    df = df.rename(columns = {
        # 'Nom': 'Nom',
        # 'Prénom': 'Prenom',
        # 'Date de naissance': 'dateNaissance',
        # 'Lieu de naissance': 'LieuNaissance',
        # 'filiereetud': 'Filiere'
        'Identifiant Externe': 'NumeroEtudiant',
        'Date de passage de la certification': 'DatePassage',
        'Numéro de certification': 'NumCertification',
        'Nombre de Pix': 'ScorePix',
        'Statut': 'Statut',
        'Session': 'Session',
        '1.1': 'Rechercher_de_l_information',
        '1.2': 'Evaluer_l_information_et_ses_sources',
        '1.3': 'Organiser_et_classer_l_information',
        '2.1': 'Interagir_avec_les_outils_numeriques',
        '2.2': 'Partager_et_publier_des_informations',
        '2.3': 'Collaborer_en_ligne',
        '2.4': 'Participer_aux_reseaux_sociaux',
        '3.1': 'Developper_des_documents_textuels',
        '3.2': 'Creer_des_contenus_multimedias',
        '3.3': 'Programmer',
        '3.4': 'Realiser_des_projets_techniques',
        '4.1': 'Proteger_les_donnees_personnelles_et_la_vie_privee',
        '4.2': 'Securiser_les_equipements_et_les_services',
        '4.3': 'Proteger_la_sante_et_le_bien_etre',
        '5.1': 'Resoudre_des_problemes_techniques',
        '5.2': 'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins'
        })
 
    # Connexion à la base de données
    connection = get_connection()
    df.to_sql('stats', connection, if_exists='append', index=False)
    connection.close()
    print("CSV importé avec succès !")


 
# Fonction permettant relier deux fichier CSV et d'insérer ses données dans une base de données SQLite.
# en utilisant la colonne "NumeroEtudiant" en faisant une jointure entre les deux fichiers CSV

def lecture_csv(csv_file1, csv_file2):
    print(f"Lecture fichier résultat : {csv_file1}")
    print(f"Lecture fichier filière : {csv_file2}")

    #  Lecture fichiers avec nettoyage
    df1 = pd.read_csv(csv_file1, sep=r'[,\t;]', encoding='utf-8')
    df2 = pd.read_csv(csv_file2, sep=r'[,\t;]', encoding='utf-8')

    # Nettoyage des colonnes (espaces, caractères invisibles)
    df1.columns = df1.columns.str.strip()
    df2.columns = df2.columns.str.strip()

    # Affichage des colonnes détectées
    print(" Colonnes détectées dans résultats (df1):", df1.columns.tolist())
    print(" Colonnes détectées dans filière (df2):", df2.columns.tolist())

    # Vérification
    if 'Identifiant Externe' not in df1.columns:
        print("Colonne 'Identifiant Externe' non trouvée dans le fichier de résultats.")
        return
    if 'idetud' not in df2.columns or 'filiereetud' not in df2.columns:
        print("Colonnes 'idetud' ou 'filiereetud' manquantes dans le fichier filière.")
        return

    # Renommage
    df1 = df1.rename(columns={
        'Identifiant Externe': 'NumeroEtudiant',
        'Numéro de certification': 'NumCertification',
        'Nombre de Pix': 'ScorePix',
        'Date de passage de la certification': 'DatePassage',
        'Statut': 'Statut',
        'Session': 'Session',
        '1.1': 'Rechercher_de_l_information',
        '1.2': 'Evaluer_l_information_et_ses_sources',
        '1.3': 'Organiser_et_classer_l_information',
        '2.1': 'Interagir_avec_les_outils_numeriques',
        '2.2': 'Partager_et_publier_des_informations',
        '2.3': 'Collaborer_en_ligne',
        '2.4': 'Participer_aux_reseaux_sociaux',
        '3.1': 'Developper_des_documents_textuels',
        '3.2': 'Creer_des_contenus_multimedias',
        '3.3': 'Programmer',
        '3.4': 'Realiser_des_projets_techniques',
        '4.1': 'Proteger_les_donnees_personnelles_et_la_vie_privee',
        '4.2': 'Securiser_les_equipements_et_les_services',
        '4.3': 'Proteger_la_sante_et_le_bien_etre',
        '5.1': 'Resoudre_des_problemes_techniques',
        '5.2': 'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins'
    })

    df2 = df2.rename(columns={
        'idetud': 'NumeroEtudiant',
        'filiereetud': 'Filiere',
        'AnneeUniversitaire': 'AnneeUniversitaire'
    })

    # Standardisation des identifiants
    df1['NumeroEtudiant'] = df1['NumeroEtudiant'].astype(str).str.strip()
    df2['NumeroEtudiant'] = df2['NumeroEtudiant'].astype(str).str.strip()

    if 'NumeroEtudiant' not in df1.columns or 'NumeroEtudiant' not in df2.columns:
        print("Erreur : colonne 'NumeroEtudiant' toujours manquante après renommage.")
        return

    # Fusion
    merged_df = pd.merge(df1, df2, on='NumeroEtudiant', how='inner')
    print(f"Étudiants communs trouvés : {len(merged_df)}")

    # lecture de - dans les colones qui veut dire non evaluer
    merged_df = merged_df.replace('-', pd.NA)
    merged_df = merged_df.fillna(0)

    # Colonnes autorisées
    colonnes_autorisees = [
        'NumeroEtudiant','NumCertification', 'Filiere', 'Statut', 'ScorePix', 'Session', 'DatePassage',
        'Rechercher_de_l_information', 'Evaluer_l_information_et_ses_sources',
        'Organiser_et_classer_l_information', 'Interagir_avec_les_outils_numeriques',
        'Partager_et_publier_des_informations', 'Collaborer_en_ligne',
        'Participer_aux_reseaux_sociaux', 'Developper_des_documents_textuels',
        'Creer_des_contenus_multimedias', 'Programmer', 'Realiser_des_projets_techniques',
        'Proteger_les_donnees_personnelles_et_la_vie_privee', 'Securiser_les_equipements_et_les_services',
        'Proteger_la_sante_et_le_bien_etre', 'Resoudre_des_problemes_techniques',
        'Maitriser_les_outils_numeriques_et_adapter_les_outils_a_ses_besoins','AnneeUniversitaire'
    ]

    colonnes_ignorees = [col for col in merged_df.columns if col not in colonnes_autorisees]
    if colonnes_ignorees:
        print(f"Colonnes ignorées : {colonnes_ignorees}")
    merged_df = merged_df[[col for col in merged_df.columns if col in colonnes_autorisees]]

    #Envoi en base
    conn = get_connection()
    merged_df.to_sql('stats', conn, if_exists='append', index=False)
    conn.close()

    print(f"{len(merged_df)} lignes insérées dans la base.")
