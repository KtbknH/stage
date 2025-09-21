import os
import matplotlib.pyplot as plt  # type: ignore
import seaborn as sns  # type: ignore
from .request import get_average_by_competence, get_average_by_competence_by_filiere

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

def ensure_output_dir():
    """Vérifie si le dossier rapportPDF existe, sinon le crée."""
    output_dir = 'rapportPDF'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Dossier créé : {output_dir}")

def plot_competence_averages(name):
    ensure_output_dir()
    output_path = f'rapportPDF/competence_avg{name}.png'

    df = get_average_by_competence(name)
    if df.empty:
        print("⚠️ Aucune donnée disponible pour générer le graphique.")
        return

    df_long = df.melt(var_name='competence', value_name='moyenne')

    plt.figure(figsize=(14, 7))
    sns.barplot(
        x='competence',
        y='moyenne',
        hue='competence',
        data=df_long,
        palette='Set2',
        order=competences_abbr.keys(),
        legend=False
    )
    plt.xticks(rotation=45, ha='right')
    plt.title("Moyenne par compétence (générale)")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Graphique enregistré sous {output_path} !")

def plot_competence_averages_by_filiere(name):
    ensure_output_dir()
    output_path = f'rapportPDF/competence_avg_by_filiere{name}.png'

    df = get_average_by_competence_by_filiere(name)
    if df.empty:
        print("Aucune donnée disponible pour générer le graphique.")
        return

    df_long = df.melt(id_vars=['Filiere'], var_name='competence', value_name='moyenne')
    df_long.rename(columns={'Filiere': 'filiere'}, inplace=True)

    plt.figure(figsize=(16, 8))
    sns.barplot(
        x='competence',
        y='moyenne',
        hue='filiere',
        data=df_long,
        palette='Set2',
        order=competences_abbr.keys()
    )

    plt.legend(title='Filière', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.xticks(rotation=45, ha='right')
    plt.title("Moyenne par compétence par filière")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Graphique enregistré sous {output_path} !")

def plot_histogram_by_year(name):
    ensure_output_dir()
    output_path = 'rapportPDF/histogram_by_year.png'

    df = get_average_by_competence(name)
    if df.empty:
        print("Aucune donnée disponible pour générer le graphique.")
        return

    df_long = df.melt(var_name='competence', value_name='moyenne')

    plt.figure(figsize=(14, 7))
    sns.histplot(
        data=df_long,
        x='moyenne',
        hue='competence',
        bins=30,
        kde=True,
        palette='Set2',
        multiple='stack'
    )
    plt.xticks(rotation=45, ha='right')
    plt.title("Histogramme par année")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Graphique enregistré sous {output_path} !")
