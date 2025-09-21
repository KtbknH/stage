#!/bin/bash

# Définir le fichier de marqueur pour vérifier si c'est la première exécution
SETUP_MARKER=".setup_complete"

# Fonction pour effectuer la configuration initiale
setup_environment() {
    echo "Configuration initiale en cours..."
    
    # Nettoyer les données existantes
    clear
    rm -f database/data_pix.db
    
    # Créer les tables de la base de données
    python3 -c "from src.database import create_table; create_table()"
    
    # Créer l'environnement virtuel
    python3 -m venv venv
    
    # Activer l'environnement virtuel
    . venv/bin/activate
    
    # Installer les dépendances
    pip install -r requirements.txt
    
    # Créer le fichier marqueur pour indiquer que la configuration est terminée
    touch $SETUP_MARKER
    
    # Exécuter le programme
    python3 main.py
    
    # Désactiver l'environnement virtuel
    deactivate
}

# Fonction pour exécuter le programme normalement
run_normally() {
    echo "Exécution du programme..."
    . venv/bin/activate
    python3 main.py
    deactivate
}

# Vérifier si le fichier marqueur existe pour déterminer s'il s'agit de la première exécution
if [ ! -f "$SETUP_MARKER" ]; then
    setup_environment
else
    run_normally
fi