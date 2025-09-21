import csv

def versionScolarite(fichier):
    """
    produire une version pour 
    la scolarité (enlever Date de naissance; Lieu de naissance)
    """
    with open(fichier, mode='r', newline='') as file:
        reader = csv.reader(file, delimiter=';')
        header = next(reader)  
        header.remove("Date de naissance")
        header.remove("Lieu de naissance")
        rows = [row for row in reader]

    with open(fichier, mode='w', newline='') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(header)
        writer.writerows(rows)
    print("Fichier 'versionScolarite.csv' généré avec succès.")
    return fichier

def versionAnonym(fichier):
    """
    produire une version anonyme 
    pour stats et indicateurs 
    (enlever Prénom; Nom; Date de naissance; Lieu de naissance)
    """
    with open(fichier, mode='r', newline='') as file:
        reader = csv.reader(file, delimiter=';')
        header = next(reader)
        header.remove("Prénom")
        header.remove("Nom")
        header.remove("Date de naissance")
        header.remove("Lieu de naissance")
        rows = [row for row in reader]

    with open(fichier, mode='w', newline='') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(header)
        writer.writerows(rows)
    print("Fichier 'versionAnonym.csv' généré avec succès.")
    return fichier