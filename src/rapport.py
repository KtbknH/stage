import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from fpdf import FPDF
from .charts import plot_competence_averages, plot_competence_averages_by_filiere
from .request import (
    get_average_by_competence_by_filiere, 
    get_count_by_filiere,
    get_min_score_by_filiere,
    get_max_score_by_filiere,
    get_average_score_by_filiere,
    get_all_stats,
    get_global_summary,
    get_score_distribution_by_competence
)
import os

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Rapport de certification PIX', ln=True, align='C')

    def add_image(self, path, title):
        self.ln(10)
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True)
        self.image(path, w=180)

def generate_certification_report(name):
    output_path = 'rapportPDF/BilanCertifications' + str(name) + '.pdf'
    
    # Récupération des données
    df_filieres = get_count_by_filiere(name)
    df_min = get_min_score_by_filiere(name)
    df_max = get_max_score_by_filiere(name)
    df_avg = get_average_score_by_filiere(name)
    df_comp_avg = get_average_by_competence_by_filiere(name)
    df_all = get_all_stats(name)
    summary = get_global_summary(name)

    # Nettoyer les noms de filière (majuscule + trim)
    for df in [df_filieres, df_avg, df_min, df_max, df_comp_avg]:
        df['Filiere'] = df['Filiere'].str.strip().str.upper()

    # DEBUG : Afficher les filières pour vérifier
    print("Filières dans df_filieres:", df_filieres['Filiere'].unique())
    print("Filières dans df_avg:", df_avg['Filiere'].unique())
    print("Filières dans df_min:", df_min['Filiere'].unique())
    print("Filières dans df_max:", df_max['Filiere'].unique())
    print("Filières dans df_comp_avg:", df_comp_avg['Filiere'].unique())

    # Fusion des données
    df_stats = pd.merge(pd.merge(pd.merge(df_filieres, df_avg, on='Filiere'), df_min, on='Filiere'), df_max, on='Filiere')

    # Création du PDF
    pdf = FPDF(format='A4', orientation='L')
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=10)
    pdf.set_font('Arial', '', 6)

    competences_abbr = {
        '1.1': '1.1',
        '1.2': '1.2',
        '1.3': '1.3',
        '2.1': '2.1',
        '2.2': '2.2',
        '2.3': '2.3',
        '2.4': '2.4',
        '3.1': '3.1',
        '3.2': '3.2',
        '3.3': '3.3',
        '3.4': '3.4',
        '4.1': '4.1',
        '4.2': '4.2',
        '4.3': '4.3',
        '5.1': '5.1',
        '5.2': '5.2',
    }

    headers = [('Filière', 40), ('Eff.', 8), ('Min', 8), ('Moy', 8), ('Max', 8)] + [(abbr, 8) for abbr in competences_abbr.values()]
    col_widths = [w for _, w in headers]
    row_height = 5
    x_position = 10

    # Entête
    pdf.set_font('Arial', 'B', 6)
    for text, width in headers:
        pdf.cell(width, row_height, text, 1, 0, 'C')
    pdf.ln()

    #  Mettre composantes en MAJUSCULE
    composantes = {
        'AI': ['L3 - DROIT', 'L3 - DROIT - BILINGUE', 'L2 - A.E.S', 'L2 - ECO GEST - SANTE', 'L2 - ECONOMIE GESTION', 'L2 - EGI-BILINGUE ANGLAIS', 'LPRO ASS TRANSP LOGIST'],
        'ISEL': ['INGENIEUR LOGISTIQUE 1'],
        'LSH': ['L1 - GEOGRAPHIE', 'L1 - HISTOIRE', 'L1 - LETTRES', 'L1 - SOCIOLOGIE'],
        'ST': ['DUPRES', 'DUPRESHE', 'L1 - CHIMIE - SC VIE', 'L1 - CSV OPTION SANTE', 'L1 - MIPSI']
    }
    for composante, filieres in composantes.items():
        composantes[composante] = [f.upper() for f in filieres]

    # Données
    for composante, filieres in composantes.items():
        pdf.set_fill_color(200, 200, 200)
        pdf.cell(sum(col_widths), row_height, f'COMPOSANTE: {composante}', 1, 1, 'L', fill=True)

        for filiere in filieres:
            try:
                row = df_stats[df_stats['Filiere'] == filiere].iloc[0]
                df_comp = df_comp_avg[df_comp_avg['Filiere'] == filiere].iloc[0]
            except IndexError:
                print(f"⚠️ Pas de données pour {filiere}")
                continue

            if pdf.get_y() > 190:
                pdf.add_page()
                pdf.set_xy(x_position, 10)
                pdf.set_font('Arial', '', 6)

            fill = pdf.get_y() % 2 == 0
            pdf.set_fill_color(240 if fill else 255)

            pdf.cell(col_widths[0], row_height, filiere[:25], 1, 0, 'L', fill=fill)
            pdf.cell(col_widths[1], row_height, str(row['NombreEtudiants']), 1, 0, 'C', fill=fill)
            pdf.cell(col_widths[2], row_height, f"{row['ScoreMin']:.1f}", 1, 0, 'C', fill=fill)
            pdf.cell(col_widths[3], row_height, f"{row['ScoreMoyen']:.1f}", 1, 0, 'C', fill=fill)
            pdf.cell(col_widths[4], row_height, f"{row['ScoreMax']:.1f}", 1, 0, 'C', fill=fill)

            for comp in competences_abbr.keys():
                val = df_comp.get(comp, 0)
                pdf.cell(col_widths[5], row_height, f"{val:.1f}", 1, 0, 'C', fill=fill)

            pdf.ln()

            # Ajouter le tableau des répartitions de scores
    pdf.add_page()
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 10, "Répartition des scores par compétence", 0, 1, 'C')
    
    # Récupérer les données
    df_scores = get_score_distribution_by_competence(name)
    
    # Configuration du tableau
    headers = [
        ('Filière', 30),
        ('Compétence', 40),
        *[(f'Score {i}', 8) for i in range(1, 9)]
    ]
    
    col_widths = [w for _, w in headers]
    
    # En-tête
    pdf.set_font('Arial', 'B', 6)
    for text, width in headers:
        pdf.cell(width, 6, text, 1, 0, 'C')
    pdf.ln()
    
    # Données
    pdf.set_font('Arial', '', 6)
    for filiere in df_scores['Filiere'].unique():
        pdf.set_fill_color(200, 200, 200)
        pdf.cell(sum(col_widths), 6, f'FILIERE: {filiere}', 1, 1, 'L', fill=True)
        
        df_filiere = df_scores[df_scores['Filiere'] == filiere]
        
        for _, row in df_filiere.iterrows():
            fill = pdf.get_y() % 2 == 0
            pdf.set_fill_color(230 if fill else 255)
            
            pdf.cell(col_widths[0], 6, filiere[:20], 1, 0, 'L', fill=fill)
            pdf.cell(col_widths[1], 6, row['Competence'][:30], 1, 0, 'L', fill=fill)
            
            for score in range(1, 9):
                pdf.cell(col_widths[2], 6, str(row[f'Score{score}']), 1, 0, 'C', fill=fill)
            
            pdf.ln()
            
            if pdf.get_y() > 280:
                pdf.add_page()
                pdf.set_font('Arial', '', 6)

    # Graphiques
    plot_competence_averages(name)
    plot_competence_averages_by_filiere(name)

    pdf.add_page()
    pdf.image('rapportPDF/competence_avg' + str(name) + '.png', x=10, y=20, w=275)
    pdf.add_page()
    pdf.image('rapportPDF/competence_avg_by_filiere' + str(name) + '.png', x=10, y=20, w=275)

    pdf.output(output_path)
    print(f"Rapport généré : {output_path}")
