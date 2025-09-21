import os
from .request import get_scorePix_by_filiere
import pandas as pd

def notation_par_etudiant(filiere, minimum, maximum, anneee):
    """
    Calcule une note sur 20 pour chaque étudiant d'une filière,
    en utilisant une échelle linéaire entre minimum et maximum.

    :param filiere: Nom de la filière
    :param minimum: Score (en nombre de compétences) équivalent à 10/20
    :param maximum: Score (en nombre de compétences) équivalent à 20/20
    :return: DataFrame avec NumeroEtudiant et Note (/20)
    """
    moyenne_10 = minimum * 128
    moyenne_20 = maximum * 128

    filiere = filiere.strip()
    df = get_scorePix_by_filiere(filiere , anneee)

    if df.empty:
        print("⚠️ Aucune donnée trouvée pour cette filière.")
        return pd.DataFrame(columns=["NumeroEtudiant", "Note"])

    # Convertir les scores Pix en float
    df["ScorePix"] = pd.to_numeric(df["ScorePix"], errors="coerce")
    df = df.dropna(subset=["ScorePix"])

    def calcul_note(score):
        if score < moyenne_10:
            return round((score / moyenne_10) * 10, 1)
        elif score < moyenne_20:
            return round(10 + ((score - moyenne_10) / (moyenne_20 - moyenne_10)) * 10, 1)
        else:
            return 20.0

    # Appliquer la fonction à chaque score
    df["Note"] = df["ScorePix"].apply(calcul_note)

    return df[["NumeroEtudiant", "Note"]]




def exporter_notes_csv(df_notes, output_path):
    """
    Exporte les notes des étudiants dans un fichier CSV.
    
    :param df_notes: DataFrame avec NumeroEtudiant et NoteSur20
    :param output_path: Chemin du fichier CSV à générer
    """
    if df_notes.empty:
        print("Aucun résultat à enregistrer.")
        return

    df_notes.to_csv(output_path, index=False, sep=';')
    print(f"Fichier CSV généré : {os.path.abspath(output_path)}")


