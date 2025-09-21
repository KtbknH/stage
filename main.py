from PyQt5.QtWidgets import (
    QMainWindow, QAction, QApplication, QToolBar, QComboBox, QFileDialog,
    QMessageBox, QVBoxLayout, QWidget, QLabel, QPushButton , QInputDialog,
    QDialog, QCheckBox, QDialogButtonBox, QHBoxLayout , QScrollArea, QSizePolicy,
    QGroupBox, QRadioButton
)
from PyQt5.QtGui import QKeySequence
from PyQt5.QtCore import Qt
import sys
import os
import sqlite3
import pandas as pd
import numpy as np
import yaml #type: ignore
from src.database import nettoyage , get_connection
from src.rapport import generate_certification_report
from src.lectureCSV import lecture_csv
from src.productionVersion import versionScolarite, versionAnonym 
from src.request import (
    get_filiere,
    get_all_stats,
    get_average_by_competence,
    get_stats_by_filiere,
    get_average_by_competence_by_composante,
    get_average_by_histogram_by_competence,
    get_average_by_histogram_by_filiere,
    get_score_distribution_by_competence,
    get_average_by_competence_by_view,
    get_all_stats_by_view,
    get_score_distribution_by_competence_view,
    get_view_AI,
    get_view_LSH,
    get_view_ST,
    get_view_ISEL
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import traceback
from src.notation import notation_par_etudiant , exporter_notes_csv


class DomaineDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajouter des domaines")
        self.layout = QVBoxLayout()
        self.checkboxes = {}
        for domaine in ["AI", "ST", "LSH", "ISEL"]:
            cb = QCheckBox(domaine)
            self.checkboxes[domaine] = cb
            self.layout.addWidget(cb)

        buttons = QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        self.buttonBox = QDialogButtonBox(buttons)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        self.layout.addWidget(self.buttonBox)
        self.setLayout(self.layout)

    def get_checked(self):
        return [name for name, cb in self.checkboxes.items() if cb.isChecked()]

class YearSelectionDialog(QDialog):
        def __init__(self, annees, parent=None):
            super().__init__(parent)
            self.setWindowTitle("Choisir les années")
            self.layout = QVBoxLayout()
            self.checkboxes = {}

            for annee in annees:
                cb = QCheckBox(annee)
                self.checkboxes[annee] = cb
                self.layout.addWidget(cb)

            self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            self.button_box.accepted.connect(self.accept)
            self.button_box.rejected.connect(self.reject)
            self.layout.addWidget(self.button_box)
            self.setLayout(self.layout)

        def get_selected_years(self):
            return [year for year, cb in self.checkboxes.items() if cb.isChecked()]
        

class MainWindow(QMainWindow):
    """
    MainWindow Class
    Cette classe représente la fenêtre principale de l'application Pix. Elle gère l'interface utilisateur, les menus, 
    la barre d'outils, et les interactions principales avec l'utilisateur.
    Attributes:
        fichier_filiere (str): Chemin du fichier filière importé.
        fichiers_resultats (list): Liste des chemins des fichiers de résultats importés.
        annee (str): Année universitaire sélectionnée.
        filiere (str): Filière sélectionnée.
        label_status (QLabel): Étiquette affichant les messages de statut.
        current_directory (str): Répertoire de travail actuel basé sur l'année et la filière.
    Methods:
        __init__(): Initialise la fenêtre principale et configure l'interface utilisateur.
        create_menus(): Crée les menus de l'application.
        create_toolbar(): Crée la barre d'outils de l'application.
        create_main_layout(): Configure la disposition principale de la fenêtre.
        set_annee(text): Définit l'année universitaire sélectionnée.
        set_domaine(text): Définit la filière sélectionnée.
        update_current_directory(): Met à jour le répertoire courant en fonction de l'année et de la filière.
        ensure_directory_exists(path): S'assure qu'un répertoire existe ou le crée.
        import_fichier_filiere(): Permet d'importer un fichier filière.
        import_fichiers_resultats(): Permet d'importer plusieurs fichiers de résultats.
        process_results(): Traite les fichiers de résultats en fonction du fichier filière.
        generate_statistics(): Génère des statistiques basées sur les données importées.
        generate_report(): Génère un rapport de certification.
        get_available_years(): Récupère la liste des années disponibles dans le dossier "data".
        generer_version_scolarite(): Génère une version scolarité des fichiers de résultats.
        generer_version_anonym(): Génère une version anonymisée des fichiers de résultats.
        add_academic_year(): Ajoute une nouvelle année universitaire et crée un dossier correspondant.
        update_year_combo(): Met à jour la liste déroulante des années disponibles.
        ajouter_domaines(): Ouvre une boîte de dialogue pour sélectionner des domaines et crée les dossiers correspondants.
        get_available_filieres(): Récupère la liste des filières disponibles pour l'année sélectionnée.
        update_domaine_combo(): Met à jour la liste déroulante des filières disponibles.
        update_current_directory(update_domaine_combo=True): Met à jour le répertoire courant en fonction de l'année et de la filière.
        organiser_session(): Organise une session (fonctionnalité à compléter).
        historique_sessions(): Affiche l'historique des sessions (fonctionnalité à compléter)
        histogram_by_year(): Affiche un histogramme des moyennes par compétence pour les années sélectionnées.
        histogram_by_scorePix_year(): Affiche un histogramme des scores Pix par année.
        update_filiere_combo(): Met à jour la liste déroulante des filières disponibles.
        get_view_by_composante(): Exécute la requête appropriée selon la composante sélectionnée.

    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Application Pix")
        self.setGeometry(100, 100, 800, 600)

        self.fichier_filiere = None
        self.fichiers_resultats = []
        self.annee = None
        self.domaine_selectionne = None
        self.current_directory = None
        self.fichiers = []

        self.create_menus()
        self.create_toolbar()
        self.create_main_layout()
        
        # Initialiser l'année courante à partir de la combobox si disponible
        if self.year_combo.count() > 0:
            self.annee = self.year_combo.currentText()
            self.update_current_directory()
        
        #  NOUVEAU : Mettre à jour l'état des boutons au démarrage
        
        self.statusBar().showMessage("Prêt")

    def create_menus(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("Fichier")
        action_import_filiere = QAction("Importer fichier filière", self)
        action_import_filiere.setShortcut(QKeySequence("Ctrl+F"))
        action_import_filiere.triggered.connect(self.import_fichier_filiere)
        file_menu.addAction(action_import_filiere)

        action_import_resultats = QAction("Importer résultats", self)
        action_import_resultats.setShortcut(QKeySequence("Ctrl+I"))
        action_import_resultats.triggered.connect(self.import_fichiers_resultats)
        file_menu.addAction(action_import_resultats)

        action_import_all = QAction("Importer fichier Non Anonyme", self)
        action_import_all.setShortcut(QKeySequence("Ctrl+N"))
        action_import_all.triggered.connect(self.import_fichiers_all)
        file_menu.addAction(action_import_all)

        new_menu = menubar.addMenu("Nouveau")

        add_year_action = QAction("Ajouter une année universitaire", self)
        add_year_action.setShortcut("Ctrl+A")
        add_year_action.triggered.connect(self.add_academic_year)
        new_menu.addAction(add_year_action)

        add_domaines_action = QAction("Ajouter domaines", self)
        add_domaines_action.setShortcut("Ctrl+D")
        add_domaines_action.triggered.connect(self.ajouter_domaines)
        new_menu.addAction(add_domaines_action)

        prod_menu = menubar.addMenu("Production de fichiers")

        scolarite_action = QAction("Version Scolarité", self)
        scolarite_action.setShortcut("Ctrl+S")
        scolarite_action.triggered.connect(self.generer_version_scolarite)
        prod_menu.addAction(scolarite_action)

        anonym_action = QAction("Version Anonyme", self)
        anonym_action.setShortcut("Ctrl+V")
        anonym_action.triggered.connect(self.generer_version_anonym)
        prod_menu.addAction(anonym_action)

        session_menu = menubar.addMenu("Session")

        action_organiser = QAction("Organiser une Session", self)
        action_organiser.setShortcut("Ctrl+O")
        action_organiser.triggered.connect(self.organiser_session)
        session_menu.addAction(action_organiser)

        action_session_historique = QAction("Historique des sessions", self)
        action_session_historique.setShortcut("Ctrl+H")
        action_session_historique.triggered.connect(self.historique_sessions)
        session_menu.addAction(action_session_historique)

        histogram_menu = menubar.addMenu("Histogramme")

        action_histogram = QAction("Histogramme des competence par année", self)
        action_histogram.setShortcut("Ctrl+Y")
        action_histogram.setStatusTip("Afficher l'histogramme par année")
        action_histogram.triggered.connect(self.histogram_by_year)
        histogram_menu.addAction(action_histogram)

        action_histogram_score = QAction("Histogramme des scores par année", self)
        action_histogram_score.setShortcut("Ctrl+Alt+Y")
        action_histogram_score.setStatusTip("Afficher l'histogramme des scores par année")
        action_histogram_score.triggered.connect(self.histogram_by_scorePix_year)
        histogram_menu.addAction(action_histogram_score)

    def create_toolbar(self):
        toolbar = QToolBar("Outils")
        self.addToolBar(toolbar)

        # Créer et configurer la combobox des années
        self.year_combo = QComboBox()
        years = self.get_available_years()
        self.year_combo.addItems(years)

        # Connecter le signal de changement à notre méthode
        self.year_combo.currentTextChanged.connect(self.set_annee)
        toolbar.addWidget(QLabel("Année: "))
        toolbar.addWidget(self.year_combo)

        # Combobox pour les filières
        self.combo_domaine = QComboBox()
        self.combo_domaine.currentTextChanged.connect(self.set_domaine)
        toolbar.addSeparator()
        toolbar.addWidget(QLabel("Composante: "))
        toolbar.addWidget(self.combo_domaine)

        # Combobox pour les vues SQL
        self.combo_filtre_vue = QComboBox()
        self.combo_filtre_vue.currentTextChanged.connect(self.update_stats_by_filiere)
        toolbar.addSeparator()
        toolbar.addWidget(QLabel("Filière: "))
        toolbar.addWidget(self.combo_filtre_vue)

        # radio_group = QGroupBox("Type de statistiques")
        # radio_layout = QHBoxLayout()

        # self.radio_global = QRadioButton("Globales")
        # self.radio_composante = QRadioButton("Par composante")
        # self.radio_global.setChecked(True)

        # radio_layout.addWidget(self.radio_global)
        # radio_layout.addWidget(self.radio_composante)

        # self.radio_global.toggled.connect(self.generate_statistics)
        # self.radio_composante.toggled.connect(self.generate_statistics)

        # radio_group.setLayout(radio_layout)
        # toolbar.addWidget(radio_group)

    def create_main_layout(self):
        # Widget central contenant tout
        self.central = QWidget()
        main_layout = QVBoxLayout(self.central)

        # Ajout du label de statut
        self.label_status = QLabel("Bienvenue dans l'application Pix")
        self.label_status.setAlignment(Qt.AlignCenter)
        self.label_status.setFixedHeight(20)
        main_layout.addWidget(self.label_status)

        # Graphique matplotlib
        self.canvas = FigureCanvas(plt.Figure(figsize=(10, 5)))
        self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        main_layout.addWidget(self.canvas, stretch=1) 

        # Layout horizontal pour les boutons
        button_layout = QHBoxLayout()

        # Groupe gauche
        left_buttons = QVBoxLayout()
        self.report_button = QPushButton("Rapport")
        self.report_button.clicked.connect(self.generate_report)
        self.report_button.setStyleSheet("background-color: lightblue;") 
        self.report_button.setFixedSize(100, 30)

        self.notation_button = QPushButton("Notation")
        self.notation_button.clicked.connect(self.notationEtudiant)
        self.notation_button.setStyleSheet("background-color: lightpink;")
        self.notation_button.setFixedSize(100, 30)

        left_buttons.addWidget(self.report_button)
        left_buttons.addWidget(self.notation_button)

        # Groupe centre
        center_buttons = QVBoxLayout()
        self.clean_button = QPushButton("Nettoyer")
        self.clean_button.clicked.connect(self.clean_database)
        self.clean_button.setStyleSheet("background-color: lightcoral;") 
        self.clean_button.setFixedSize(100, 30)

        self.refresh_button = QPushButton("Rafraîchir")
        self.refresh_button.clicked.connect(self.refresh_interface)
        self.refresh_button.setStyleSheet("background-color: lightgray;")
        self.refresh_button.setFixedSize(100, 30)

        center_buttons.addWidget(self.clean_button)
        center_buttons.addWidget(self.refresh_button)

        # Groupe droite
        right_buttons = QVBoxLayout()
        self.process_button = QPushButton("Traiter")
        self.process_button.clicked.connect(self.process_results)
        # NOUVEAU : Style initial (grisé)
        self.process_button.setFixedSize(100, 30)

        self.stats_count_click = 0  # Compteur pour le nombre de clics sur le bouton Stats
        self.stats_button = QPushButton("Stats")
        self.stats_button.clicked.connect(self.generate_statistics)
        self.stats_button.setStyleSheet("background-color: lightyellow;")
        self.stats_button.setFixedSize(100, 30)

        right_buttons.addWidget(self.process_button)
        right_buttons.addWidget(self.stats_button)

        # Ajouter les groupes de boutons
        button_layout.addLayout(left_buttons)
        button_layout.addStretch()
        button_layout.addLayout(center_buttons)
        button_layout.addStretch()
        button_layout.addLayout(right_buttons)

        # Ajouter le layout des boutons au layout principal
        main_layout.addLayout(button_layout)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        # S'assurer que le widget central a une taille appropriée
        self.central.adjustSize()
        # ou définir explicitement :
        #self.central.setMinimumHeight(1000)  # si le contenu est haut

        scroll_area.setWidget(self.central)

        # Appliquer le scroll area à la fenêtre
        self.setCentralWidget(scroll_area)

    def set_annee(self, text):
        if text:  # Seulement si text n'est pas vide
            self.annee = text
            self.statusBar().showMessage(f"Année sélectionnée : {text}")
            
            # Mettre à jour le répertoire courant
            self.update_current_directory()
            
            # NOUVEAU : Mettre à jour l'état des boutons
            self.update_buttons_state()

    def set_domaine(self, text):
        self.domaine_selectionne = text
        self.statusBar().showMessage(f"Composante sélectionnée : {text}")
        
        # Mettre à jour le répertoire courant
        self.update_current_directory(update_domaine_combo=False)
        
        # Mettre à jour la liste des filières basée sur la composante
        self.update_filiere_combo()

    def update_current_directory(self):
        """Met à jour le répertoire courant en fonction de l'année et de la filière sélectionnées."""
        if not self.annee:
            self.current_directory = None
            return
        
        # Répertoire de base pour l'année
        base_dir = os.path.join("data", self.annee)
        
        # S'assurer que le répertoire de l'année existe
        self.ensure_directory_exists(base_dir)
        
        # Si une filière est sélectionnée, utiliser son sous-répertoire
        if self.domaine_selectionne:
            domaine_dir = os.path.join(base_dir, self.domaine_selectionne)
            self.ensure_directory_exists(domaine_dir)
            self.current_directory = domaine_dir
        else:
            self.current_directory = base_dir
        
        self.statusBar().showMessage(f"Répertoire actuel : {self.current_directory}", 3000)

    def ensure_directory_exists(self, path):
        """S'assure qu'un répertoire existe et le crée si nécessaire."""
        if not os.path.exists(path) and self.domaine_selectionne != "Toutes les composantes":
            os.makedirs(path)
            self.statusBar().showMessage(f"📁 Dossier créé : {path}", 3000)
        return path
    
    def import_fichier_filiere(self):
        # Définir le répertoire initial selon l'année sélectionnée
        initial_dir = "."
        if self.annee:
            dir_annee = os.path.join("data", self.annee , "filiere")
            if os.path.exists(dir_annee):
                initial_dir = dir_annee

        path, _ = QFileDialog.getOpenFileName(self, "Fichier filiere", initial_dir, "CSV (*.csv)")
        if path:
            self.fichier_filiere = path
            self.statusBar().showMessage(f"Fichier filière importé : {os.path.basename(path)}")
            # NOUVEAU : Mettre à jour l'état des boutons
            self.update_buttons_state()
        else:
            QMessageBox.warning(self, "Fichier invalide", "Veuillez sélectionner le fichier liste_NumEudiant_filiere.csv.")

    def import_fichiers_resultats(self):
        # Utiliser le répertoire courant comme point de départ
        initial_dir = "."

        if self.annee and self.domaine_selectionne == "Toutes les composantes":
            initial_dir = os.path.join("data", self.annee)
        else:
            dir_annee = os.path.join("data", self.annee , self.domaine_selectionne)
            if os.path.exists(dir_annee):
                initial_dir = dir_annee

        path, _ = QFileDialog.getOpenFileNames(self, "Fichier resultat(s)", initial_dir, "CSV (*.csv)")
        if path:
            self.fichiers_resultats = path
            self.statusBar().showMessage(f"{len(path)} fichiers résultats importés.")
            #  NOUVEAU : Mettre à jour l'état des boutons
            self.update_buttons_state()

    def import_fichiers_all(self):
        initial_dir = "."

        path, _ = QFileDialog.getOpenFileNames(self, "Fichiers non Anonyme", initial_dir, "CSV (*.csv)")
        if path:
            self.fichiers = path
            #  NOUVEAU : Mettre à jour l'état des boutons si nécessaire
            self.update_buttons_state()

    def process_results(self):
        # Cette vérification n'est plus nécessaire car le bouton est déjà grisé
        # mais on la garde par sécurité
        if not self.fichier_filiere or not self.fichiers_resultats:
            QMessageBox.warning(self, "Erreur", "Importez d'abord les fichiers.")
            return

        # Indicateur de progression
        self.process_button.setText("En cours...")
        self.process_button.setEnabled(False)
        self.process_button.setStyleSheet("background-color: orange; color: white;")
        
        try:
            for i, fichier in enumerate(self.fichiers_resultats, 1):
                self.importer_si_nouveau(fichier, self.fichier_filiere)
                # Mise à jour du progrès
                self.process_button.setText(f"{i}/{len(self.fichiers_resultats)}")
                QApplication.processEvents()  # Actualiser l'interface

            self.label_status.setText("✅ Traitement terminé avec succès")
            self.statusBar().showMessage("✅ Tous les fichiers ont été traités", 3000)
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur durant le traitement : {str(e)}")
            self.label_status.setText("❌ Erreur durant le traitement")
        
        finally:
            # Restaurer le bouton
            self.process_button.setText("Traiter")
            self.fichiers_resultats = []  # Réinitialiser la liste des fichiers traités

    def importer_si_nouveau(self, fichier, fichier_filiere):
        try:
            # Vérifier si le fichier a déjà été importé
            with get_connection() as check_conn:
                cursor = check_conn.cursor()
                df_check = pd.read_csv(fichier, sep=';', encoding='utf-8')
                num = df_check.iloc[0]["Identifiant Externe"]
                cursor.execute("SELECT * FROM stats WHERE NumeroEtudiant = ?", (num,))
                if cursor.fetchone():
                    QMessageBox.information(self, "Doublon", f"Le fichier '{os.path.basename(fichier)}' a déjà été importé.")
                    return

            # Si pas importé, on traite
            lecture_csv(fichier, fichier_filiere)
            self.statusBar().showMessage(f"✅ Fichier importé : {os.path.basename(fichier)}")

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f" Vous essayer d'importer un fichier existant dans la bases de données")
            return
        
    def generate_statistics(self):
        """Affiche les statistiques selon la filière sélectionnée, avec boxplot et info-bulles interactives."""
        if getattr(self, "_is_generating_stats", False):
            return  # Déjà en cours d'exécution, on quitte
        self._is_generating_stats = True
        self._stats_empty_alerted = True  

        try:
            filiere = self.filiere_selectionnee.strip() if hasattr(self, 'filiere_selectionnee') and self.filiere_selectionnee else ""
            domaine = self.domaine_selectionne.strip() if hasattr(self, 'domaine_selectionne') and self.domaine_selectionne else ""

            # Cas 1 : Global - Toutes les composantes et toutes les filières
            if domaine == "Toutes les composantes" and filiere == "Toutes les filières":
                df1 = get_all_stats(self.annee)
                df = get_average_by_competence(self.annee)
                titre = f"Moyennes par compétence - Année {self.annee} - {df1.shape[0]} étudiants"

            # Cas 2 : Une filière précise
            elif filiere and filiere != "Toutes les filières":
                df1 = get_stats_by_filiere(filiere, self.annee)
                df = get_average_by_competence_by_composante(filiere, self.annee)
                titre = f"Moyennes par compétence - {filiere} - Année {self.annee} - {df1.shape[0]} étudiants"

            # Cas 3 : Toutes les filières d'une composante (vue SQL)
            elif filiere == "Toutes les filières" and domaine and domaine != "Toutes les composantes":
                df1 = get_all_stats_by_view(self.annee, domaine)
                df = get_average_by_competence_by_view(self.annee, domaine)
                titre = f"Moyennes par compétence - Toutes les filières ({domaine}) - Année {self.annee} - {df1.shape[0]} étudiants"

            # Cas impossible ou non sélectionné
            else:
                self.label_status.setText("Sélection incomplète. Veuillez choisir une composante ou une filière.")
                return

            if df1.empty or df.empty:
                if not (hasattr(self, '_stats_empty_alerted') and self._stats_empty_alerted):
                    QMessageBox.information(self, "Info", "Aucune donnée à afficher.")
                    self._stats_empty_alerted = True
                return

            df_numeric = df.select_dtypes(include='number')
            df1_numeric = df1.select_dtypes(include='number')

            if self.domaine_selectionne == "Toutes les composantes":
                df_distribution = get_score_distribution_by_competence(self.annee)
            elif self.domaine_selectionne in ["AI", "ST", "LSH", "ISEL"]:
                df_distribution = get_score_distribution_by_competence_view(self.annee, self.domaine_selectionne)
            else:
                df_distribution = pd.DataFrame()

            self.competence_stats = {}
            for col in df1_numeric.columns:
                data = df1_numeric[col].dropna()
                if not data.empty:
                    stats = {
                        'count': len(data),
                        'mean': data.mean(),
                        'min': data.min(),
                        'max': data.max(),
                        'std': data.std(),
                        'median': data.median()
                    }

                    if not df_distribution.empty:
                        comp_dist = df_distribution[df_distribution['Competence'] == col]
                        if (
                            hasattr(self, 'filiere_selectionnee')
                            and self.filiere_selectionnee
                            and self.filiere_selectionnee != "Toutes les filières"
                        ):
                            comp_dist = comp_dist[comp_dist['Filiere'] == self.filiere_selectionnee]

                        if not comp_dist.empty:
                            score_cols = [f'Score{i}' for i in range(1, 9)]
                            total_scores = comp_dist[score_cols].sum()

                            stats['distribution'] = {
                                f'Score_{i}': total_scores.get(f'Score{i}', 0) for i in range(1, 9)
                            }

                    self.competence_stats[col] = stats

            self.canvas.figure.clear()
            self.ax1 = self.canvas.figure.add_subplot(211)
            self.ax2 = self.canvas.figure.add_subplot(212)

            # Générer les couleurs correspondant à la légende
            colors = [f'C{i}' for i in range(len(df_numeric.columns))]
            
            # Graphique en barres avec couleurs spécifiées
            df_numeric.T.plot(kind='bar', ax=self.ax1, legend=False, color=colors)
            self.ax1.bar(range(len(df_numeric.columns)), df_numeric.mean(), color=colors)
            self.ax1.set_title(titre, fontsize=12, fontweight='bold')
            self.ax1.set_ylabel("Score moyen")
            self.ax1.tick_params(axis='x', rotation=45)

            # Boxplot original (sans modification des couleurs)
            df1_numeric.plot(kind='box', ax=self.ax2)
            self.ax2.set_title("Distribution (boxplot) des scores par compétence", fontsize=12, fontweight='bold')
            self.ax2.set_ylabel("Score")
            self.ax2.tick_params(axis='x', rotation=45)

            self.annotation = self.ax1.annotate('', xy=(0,0), xytext=(20,20),
                                                textcoords="offset points",
                                                bbox=dict(boxstyle="round,pad=0.5", fc="yellow", alpha=0.8),
                                                arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0"),
                                                fontsize=10, visible=False)

            self.annotation2 = self.ax2.annotate('', xy=(0,0), xytext=(20,20),
                                                textcoords="offset points",
                                                bbox=dict(boxstyle="round,pad=0.5", fc="lightblue", alpha=0.8),
                                                arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0"),
                                                fontsize=10, visible=False)

            self.total_competences = len(self.competence_stats)

            # Afficher des valeur moyennes au-dessus des barres
            for i, (competence, stats) in enumerate(self.competence_stats.items()):
                mean_value = stats['mean']
                self.ax1.text(i, mean_value + 0.05, f"{mean_value:.2f}", ha='center', va='bottom', fontsize=8)

            self.canvas.mpl_connect('motion_notify_event', self.on_motion_statistics)
            self.canvas.mpl_connect('axes_leave_event', self.on_leave_statistics)

            # Ajouter des légendes aux graphiques
            self.add_legends_to_statistics()

            self.canvas.figure.tight_layout()
            self.canvas.draw()

            total_students = max((stats['count'] for stats in self.competence_stats.values()), default=0)
            self.label_status.setText(f"Statistiques générées pour {total_students} étudiants. Survolez les graphiques pour plus de détails.")

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la génération des statistiques : {str(e)}")
        finally:
            self._is_generating_stats = False 

    def on_motion_statistics(self, event):
        """Gère le survol de la souris sur les graphiques de statistiques."""
        # Gestion du survol sur le graphique en barres
        if event.inaxes == self.ax1:
            for i, (competence, stats) in enumerate(self.competence_stats.items()):
                # Vérifier si la souris est sur une barre
                bar_x = i
                bar_width = 0.8
                bar_height = stats['mean']
                
                if (bar_x - bar_width/2 <= event.xdata <= bar_x + bar_width/2 and 
                    0 <= event.ydata <= bar_height):
                    
                    # Créer le texte de l'info-bulle
                    tooltip_text = (f"Compétence: {competence}\n"
                                f"Nombre d'étudiants: {stats['count']}\n"
                                f"Moyenne: {stats['mean']:.2f}\n"
                                f"Minimum: {stats['min']:.2f}\n"
                                f"Maximum: {stats['max']:.2f}\n"
                                f"Médiane: {stats['median']:.2f}")
                    
                    # Ajouter la répartition des scores si disponible
                    if 'distribution' in stats:
                        tooltip_text += "\n\nRépartition des scores :"
                        for score in range(1, 9):
                            count = stats['distribution'].get(f'Score_{score}', 0)
                            if count > 0:
                                percentage = (count / stats['count']) * 100
                                tooltip_text += f"\n  Score {score}: {count} ({percentage:.1f}%)"
                    
                    # Déterminer la position de l'info-bulle
                    # Si on est dans les 2 dernières compétences, positionner à gauche
                    if i >= self.total_competences - 2:
                        offset_x = -150  # Position à gauche
                        ha_align = 'right'
                    else:
                        offset_x = 20   # Position à droite (par défaut)
                        ha_align = 'left'
                    
                    self.annotation.xy = (event.xdata, event.ydata)
                    self.annotation.xytext = (offset_x, 20)
                    self.annotation.set_ha(ha_align)
                    self.annotation.set_text(tooltip_text)
                    self.annotation.set_visible(True)
                    self.annotation2.set_visible(False)
                    self.canvas.draw_idle()
                    return
            
            # Si on n'est sur aucune barre, cacher l'annotation
            self.annotation.set_visible(False)
            self.canvas.draw_idle()
        
        # Gestion du survol sur le boxplot
        elif event.inaxes == self.ax2:
            competence_names = list(self.competence_stats.keys())
            
            # Calculer la largeur approximative de chaque boîte
            n_boxes = len(competence_names)
            if n_boxes > 0:
                box_width = 0.8
                
                for i, competence in enumerate(competence_names):
                    box_x = i + 1  # Les boîtes commencent à x=1
                    
                    if (box_x - box_width/2 <= event.xdata <= box_x + box_width/2):
                        stats = self.competence_stats[competence]
                        
                        # Créer le texte de l'info-bulle pour le boxplot
                        tooltip_text = (f"Compétence: {competence}\n"
                                    f"Nombre d'étudiants: {stats['count']}\n"
                                    f"Moyenne: {stats['mean']:.2f}\n"
                                    f"Médiane: {stats['median']:.2f}\n"
                                    f"Minimum: {stats['min']:.2f}\n"
                                    f"Maximum: {stats['max']:.2f}\n"
                                    f"Écart-type: {stats['std']:.2f}")
                        
                        # Ajouter la répartition des scores si disponible
                        if 'distribution' in stats:
                            tooltip_text += "\n\nRépartition des scores :"
                            for score in range(1, 9):
                                count = stats['distribution'].get(f'Score_{score}', 0)
                                if count > 0:
                                    percentage = (count / stats['count']) * 100
                                    tooltip_text += f"\n  Score {score}: {count} ({percentage:.1f}%)"
                        
                        # Déterminer la position de l'info-bulle pour le boxplot
                        # Si on est dans les 2 dernières compétences, positionner à gauche
                        if i >= self.total_competences - 2:
                            offset_x = -150  # Position à gauche
                            ha_align = 'right'
                        else:
                            offset_x = 20   # Position à droite (par défaut)
                            ha_align = 'left'
                        
                        self.annotation2.xy = (event.xdata, event.ydata)
                        self.annotation2.xytext = (offset_x, 20)
                        self.annotation2.set_ha(ha_align)
                        self.annotation2.set_text(tooltip_text)
                        self.annotation2.set_visible(True)
                        self.annotation.set_visible(False)
                        self.canvas.draw_idle()
                        return
            
            # Si on n'est sur aucune boîte, cacher l'annotation
            self.annotation2.set_visible(False)
            self.add_legends_to_statistics()
            self.canvas.draw_idle()

    def on_leave_statistics(self, event):
        """Cache les info-bulles quand la souris quitte la zone des graphiques."""
        self.annotation.set_visible(False)
        self.annotation2.set_visible(False)
        self.canvas.draw_idle()  

    def generate_report(self):
        generate_certification_report(self.annee)
        self.label_status.setText("Rapport généré")
        self.statusBar().showMessage("✅ Rapport généré dans rapportPDF/BilanCertifications" + str(self.annee), 3000)

    def get_available_years(self):
        data_dir = "data"
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)  # Créer le dossier data s'il n'existe pas
            return []
        
        # Récupérer tous les sous-dossiers dans "data" qui sont des années valides
        years = sorted([
            name for name in os.listdir(data_dir)
            if os.path.isdir(os.path.join(data_dir, name)) and name.isdigit() and len(name) == 4
        ])
        
        return years
        
    def generer_version_scolarite(self):
        if not self.fichiers_resultats:
            QMessageBox.warning(self, "Aucun fichier", "Veuillez importer d'abord un fichier de résultats.")
            return
        
        if not self.annee:
            QMessageBox.warning(self, "Erreur", "Sélectionnez d'abord une année.")
            return
            
        for fichier in self.fichiers_resultats:
            path = versionScolarite(fichier)
            self.statusBar().showMessage(f"✅ Fichier scolarité généré : {path}", 3000)

    def generer_version_anonym(self):
        if not self.fichiers_resultats:
            QMessageBox.warning(self, "Aucun fichier", "Veuillez importer d'abord un fichier de résultats.")
            return
            
        if not self.annee:
            QMessageBox.warning(self, "Erreur", "Sélectionnez d'abord une année.")
            return
        
        for fichier in self.fichiers_resultats:
            path = versionAnonym(fichier)
            self.statusBar().showMessage(f"✅ Fichier anonymisé généré : {path}", 3000)

    def add_academic_year(self):
        nouvelle_annee, ok = QInputDialog.getText(self, "Ajouter une année", "Entrez une nouvelle année (ex: 2026):")
        if ok and nouvelle_annee.isdigit() and len(nouvelle_annee) == 4:
            dossier_path = os.path.join("data", nouvelle_annee)

            # Créer le dossier principal de l'année si nécessaire
            if not os.path.exists(dossier_path):
                os.makedirs(dossier_path)
                self.statusBar().showMessage(f"📁 Dossier créé : {dossier_path}", 3000)
            else:
                QMessageBox.information(self, "Dossier existant", f"Le dossier pour l'année {nouvelle_annee} existe déjà.")

            # Créer le sous-dossier "filiere" s'il n'existe pas
            dossier_filiere = os.path.join(dossier_path, "filiere")
            if not os.path.exists(dossier_filiere):
                os.makedirs(dossier_filiere)
                self.statusBar().showMessage(f"📁 Dossier créé : {dossier_filiere}", 3000)

            # Ajouter l'année à la combo si elle n'y est pas encore
            if self.year_combo.findText(nouvelle_annee) == -1:
                self.year_combo.addItem(nouvelle_annee)

            # Sélectionner l'année ajoutée
            index = self.year_combo.findText(nouvelle_annee)
            if index >= 0:
                self.year_combo.setCurrentIndex(index)

        else:
            QMessageBox.warning(self, "Entrée invalide", "Veuillez entrer une année valide à 4 chiffres.")

    def update_year_combo(self):
        # Sauvegarder la sélection actuelle
        current_year = self.year_combo.currentText()
        
        # Mettre à jour la liste des années
        years = self.get_available_years()
        self.year_combo.clear()
        self.year_combo.addItems(years)
        
        # Restaurer la sélection si possible
        if current_year and current_year in years:
            index = self.year_combo.findText(current_year)
            self.year_combo.setCurrentIndex(index)
    
    def ajouter_domaines(self):
        dialog = DomaineDialog(self)
        if dialog.exec_():
            domaines = dialog.get_checked()
            if self.annee:
                for d in domaines:
                    dossier = os.path.join("data", self.annee, d)
                    if not os.path.exists(dossier):
                        os.makedirs(dossier)
                
                # Mettre à jour le répertoire courant si une filière est sélectionnée
                self.update_current_directory()
                QMessageBox.information(self, "Création", f"Dossiers créés : {', '.join(domaines)}")
            else:
                QMessageBox.warning(self, "Erreur", "Sélectionnez d'abord une année.")

    def get_available_filieres(self):
        if not self.annee:
            return []

        annee_dir = os.path.join("data", self.annee)
        if not os.path.exists(annee_dir):
            return []

        # Récupérer tous les sous-dossiers dans le dossier de l'année sélectionnée
        filieres = sorted([
            name for name in os.listdir(annee_dir)
            if os.path.isdir(os.path.join(annee_dir, name)) and name != "filiere"
        ])

        return filieres

    def update_domaine_combo(self):
        # Sauvegarder la sélection actuelle
        current_composante = self.combo_domaine.currentText()

        # Mettre à jour la liste des composantes
        domaines = self.get_available_filieres()  # on suppose que ce sont les noms de composantes
        self.combo_domaine.clear()
        
        # Ajouter "Toutes les composantes" en premier
        self.combo_domaine.addItem("Toutes les composantes")

        # Ajouter les autres composantes
        self.combo_domaine.addItems(sorted(domaines))

    def update_current_directory(self, update_domaine_combo=True):
        """Met à jour le répertoire courant en fonction de l'année et de la filière sélectionnées."""
        if not self.annee:
            self.current_directory = None
            return

        # Répertoire de base pour l'année
        base_dir = os.path.join("data", self.annee)

        # S'assurer que le répertoire de l'année existe
        self.ensure_directory_exists(base_dir)

        # Mettre à jour la liste des filières disponibles si nécessaire
        if update_domaine_combo:
            self.update_domaine_combo()

        # Si une filière est sélectionnée, utiliser son sous-répertoire
        if self.domaine_selectionne:
            domaine_dir = os.path.join(base_dir, self.domaine_selectionne)
            self.ensure_directory_exists(domaine_dir)
            self.current_directory = domaine_dir
        else:
            self.current_directory = base_dir

        self.statusBar().showMessage(f"Répertoire actuel : {self.current_directory}", 3000)

    def organiser_session(self):
        if not self.annee:
            QMessageBox.warning(self, "Erreur", "Sélectionnez d'abord une année.")
            return
        
        # Implémentation à compléter
        pass

    def historique_sessions(self):
        if not self.annee:
            QMessageBox.warning(self, "Erreur", "Sélectionnez d'abord une année.")
            return
            
        # Implémentation à compléter
        pass

    def histogram_by_year(self):
        # Vérifier les années disponibles
        annees = self.get_available_years()
        if not annees:
            QMessageBox.warning(self, "Erreur", "Aucune année disponible.")
            return

        dialog = YearSelectionDialog(annees, self)
        if dialog.exec_():
            annees_selectionnees = dialog.get_selected_years()
            if not annees_selectionnees:
                QMessageBox.information(self, "Aucune sélection", "Veuillez sélectionner au moins une année.")
                return

            # Effacer l'ancien graphique
            self.canvas.figure.clear()
            ax = self.canvas.figure.add_subplot(111)

            # Récupération et affichage des données
            for annee in annees_selectionnees:
                df = get_average_by_histogram_by_competence(annee)
                df_numeric = df.select_dtypes(include='number')
                if not df_numeric.empty:
                    df_numeric.T.plot(kind='line', ax=ax, label=annee)

            ax.set_title("Histogramme des moyennes par compétence")
            ax.set_ylabel("Score moyen")
            ax.set_xticklabels(df_numeric.columns, rotation=45, ha='right')
            ax.legend(title="Année", loc="upper right")
            self.canvas.draw()
            self.label_status.setText("Histogramme généré.")
            pass

    def histogram_by_scorePix_year(self):
        # Vérifier les années disponibles
        annees = self.get_available_years()
        if not annees:
            QMessageBox.warning(self, "Erreur", "Aucune année disponible.")
            return

        dialog = YearSelectionDialog(annees, self)
        if dialog.exec_():
            annees_selectionnees = dialog.get_selected_years()
            if not annees_selectionnees:
                QMessageBox.information(self, "Aucune sélection", "Veuillez sélectionner au moins une année.")
                return

            # Effacer l'ancien graphique
            self.canvas.figure.clear()
            ax = self.canvas.figure.add_subplot(111)

            # Récupération et affichage des données
            for annee in annees_selectionnees:
                df = get_average_by_histogram_by_filiere(annee)
                df_numeric = df.select_dtypes(include='number')
                if not df_numeric.empty:
                    df_numeric.T.plot(kind='line', ax=ax, label=annee)

            ax.set_title("Histogramme des moyennes par score Pix")
            ax.set_ylabel("Score moyen")
            ax.set_xticklabels(df_numeric.columns, rotation=45, ha='right')
            ax.legend(title="Année", loc="upper right")
            self.canvas.draw()
            self.label_status.setText("Histogramme généré.")
            pass

    def get_view_by_composante(self, composante, annee=None):
        """
        Exécute la requête appropriée selon la composante sélectionnée.
        
        Args:
            composante (str): La composante sélectionnée ('AI', 'ST', 'LSH', 'ISEL')
            annee (str, optional): L'année pour filtrer les données
            
        Returns:
            pandas.DataFrame: Les données filtrées selon la composante
        """
        if annee is None:
            annee = self.annee
            
        try:
            if composante == "AI":
                return get_view_AI(annee)
            elif composante == "ST":
                return get_view_ST(annee)
            elif composante == "LSH":
                return get_view_LSH(annee)
            elif composante == "ISEL":
                return get_view_ISEL(annee)
            else:
                # Si aucune composante spécifique, retourner toutes les filières
                return get_filiere(annee)
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de l'exécution de la requête pour {composante}: {str(e)}")
            return pd.DataFrame()  # Retourner un DataFrame vide en cas d'erreur

    def update_filiere_combo(self):
        """Met à jour la liste des filières depuis la base de données selon la composante sélectionnée"""
        try:
            # Vérifier si une année est sélectionnée
            if not self.annee:
                self.combo_filtre_vue.clear()
                self.combo_filtre_vue.addItem("Sélectionnez d'abord une année")
                return
            
            df_filiere = get_filiere(self.annee)

            # Si une composante est sélectionnée, utiliser la vue spécifique
            if self.domaine_selectionne and self.domaine_selectionne in ["AI", "ST", "LSH", "ISEL"]:
                df_filiere = self.get_view_by_composante(self.domaine_selectionne, self.annee)
                
                # Vérifier si le DataFrame contient des données
                if not df_filiere.empty and 'Filiere' in df_filiere.columns:
                    fil = df_filiere['Filiere'].unique().tolist()
                    self.combo_filtre_vue.clear()
                    self.combo_filtre_vue.addItem("Toutes les filières")  # Option par défaut
                    self.combo_filtre_vue.addItems(sorted(fil))
                    
                    # Message de confirmation
                    self.statusBar().showMessage(f"Filières chargées pour la composante {self.domaine_selectionne}: {len(fil)} filières trouvées", 3000)
                else:
                    # Aucune donnée trouvée pour cette composante
                    self.combo_filtre_vue.clear()
                    self.combo_filtre_vue.addItem(f"Aucune filière pour {self.domaine_selectionne}")
                    self.statusBar().showMessage(f"Aucune filière trouvée pour la composante {self.domaine_selectionne}", 3000)

            elif self.domaine_selectionne == "Toutes les composantes" and not df_filiere.empty and 'Filiere' in df_filiere.columns:
                # Si "Toutes les composantes" est sélectionné, charger toutes les filières
                fil = get_filiere(self.annee)['Filiere'].unique().tolist()
                self.combo_filtre_vue.clear()
                self.combo_filtre_vue.addItem("Toutes les filières")  # Option par défaut
                self.combo_filtre_vue.addItems(sorted(fil))
                self.statusBar().showMessage(f"Toutes les filières chargées: {len(fil)} filières trouvées", 3000)
            else:
                # Aucune composante sélectionnée, utiliser toutes les filières
                self.combo_filtre_vue.clear()
                self.combo_filtre_vue.addItem("Aucune filière")  # Option par défaut   
                self.statusBar().showMessage(f"La bases des données est vide", 3000)
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du chargement des filières : {str(e)}")
            self.combo_filtre_vue.clear()
            self.combo_filtre_vue.addItem("Erreur de chargement")

    def update_stats_by_filiere(self, filiere_selectionnee):
        """Stocke la filière sélectionnée pour l'affichage des stats"""
        try:
            self.filiere_selectionnee = filiere_selectionnee
            
            # Message différent selon la sélection
            if filiere_selectionnee == "Toutes les filières":
                message = f"Toutes les filières sélectionnées"
            elif filiere_selectionnee.startswith("Aucune") or filiere_selectionnee.startswith("Erreur") or filiere_selectionnee.startswith("Sélectionnez"):
                message = filiere_selectionnee
            else:
                message = f"Filière sélectionnée : {filiere_selectionnee}"
            
            # Mettre à jour l'état des boutons
            self.update_buttons_state()
            
            # Vérifier si le bouton stats a déjà été cliqué au moins une fois
            if self.stats_count_click >= 1:
                self.generate_statistics()
            self.stats_count_click += 1

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la sélection de la filière : {str(e)}")

    def clean_database(self):
        # Confirmation avant nettoyage
        reply = QMessageBox.question(self, "Confirmation", 
                                   "Êtes-vous sûr de vouloir nettoyer la base de données ?\nCette action est irréversible.", 
                                   QMessageBox.Yes | QMessageBox.No, 
                                   QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                # Appel de la fonction de nettoyage
                self.canvas.figure.clear()  
                self.canvas.draw()
                nettoyage()
                self.statusBar().showMessage("✅ Nettoyage de la base de données terminé", 3000)
                self.label_status.setText("Base de données nettoyée")

                # Rafraîchir l'interface après nettoyage
                self.refresh_interface()
                
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Erreur lors du nettoyage : {str(e)}")

    def notationEtudiant(self):
        if not hasattr(self, 'filiere_selectionnee') or not self.filiere_selectionnee:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner une filière.")
            return

        if self.filiere_selectionnee in ["Toutes les filières", "Aucune filière", "Erreur de chargement", "Sélectionnez d'abord une année"]:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner une filière spécifique.")
            return

        # Création de la boîte de dialogue personnalisée
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Choix de la méthode")
        msg_box.setText("Souhaitez-vous utiliser un fichier de configuration ou entrer les seuils manuellement ?")
        config_button = msg_box.addButton("📄 Fichier config", QMessageBox.AcceptRole)
        custom_button = msg_box.addButton("✅ Manuellement", QMessageBox.YesRole)
        cancel_button = msg_box.addButton(QMessageBox.Cancel)

        msg_box.exec_()

        # Initialisation des variables
        seuil_min = seuil_max = None
        proceed = False

        if msg_box.clickedButton() == custom_button:
            # Saisie manuelle
            seuil_min, ok_min = QInputDialog.getInt(self, "Niveau minimal", "Entrez le seuil (niveau) minimal (1 à 8) :", min=1, max=8)
            if not ok_min:
                self.label_status.setText("Notation annulée.")
                return

            seuil_max, ok_max = QInputDialog.getInt(self, "Niveau maximal", "Entrez le seuil (niveau) maximal (1 à 8) :", min=seuil_min, max=8)
            if not ok_max:
                self.label_status.setText("Notation annulée.")
                return

            proceed = True

        elif msg_box.clickedButton() == config_button:
            try:
                with open("config.yml", "r") as f:
                    config = yaml.safe_load(f)
                    seuil_min = config.get("min", 2)
                    seuil_max = config.get("max", 4)
                    proceed = True
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Erreur lors du chargement du fichier config.yml : {e}")
                return

        else:
            # Bouton Annuler
            self.label_status.setText("Notation annulée par l'utilisateur.")
            return

        # Traitement si tout est OK
        if proceed:
            try:
                df_notes = notation_par_etudiant(self.filiere_selectionnee, seuil_min, seuil_max , self.annee)

                if df_notes.empty:
                    QMessageBox.information(self, "Aucune donnée", "Aucune donnée disponible pour cette filière.")
                    return

                dossier = os.path.join(".", "notes", self.annee)
                os.makedirs(dossier, exist_ok=True)
                nom_fichier = os.path.join(dossier, f"notes_{self.filiere_selectionnee.replace(' ', '_')}.csv")

                exporter_notes_csv(df_notes, nom_fichier)

                QMessageBox.information(self, "Succès", f"✅ Fichier généré : {nom_fichier}")
                self.label_status.setText("Notation des étudiants terminée.")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Une erreur est survenue : {e}")

    def refresh_interface(self):
        """
        Rafraîchit les composants dynamiques de l'interface : combos, statuts, dossier courant, etc.
        """
        try:
            self.update_year_combo()
            self.update_domaine_combo()
            self.update_filiere_combo()
            self.canvas.figure.clear()
            self.update_current_directory()
            self. clear_files()
            # NOUVEAU : Mettre à jour l'état des boutons
            self.update_buttons_state()
            self.statusBar().showMessage("Interface mise à jour", 2000)
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du rafraîchissement : {str(e)}")

    def update_buttons_state(self):
        """Met à jour l'état des boutons selon les fichiers disponibles"""
        
        # Vérifier si les fichiers nécessaires sont présents
        has_filiere = self.fichier_filiere is not None
        has_resultats = len(self.fichiers_resultats) > 0
        can_process = has_filiere and has_resultats
        has_filiere_select = hasattr(self, 'filiere_selectionnee') and self.filiere_selectionnee and \
                            self.filiere_selectionnee not in ["Aucune filière","Aucune filière pour " + self.domaine_selectionne, 
                                                            "Erreur de chargement", "Sélectionnez d'abord une année"]
       
        
        # Bouton Traiter
        if can_process:
            self.process_button.setEnabled(True)
            self.process_button.setStyleSheet("background-color: lightgreen;")
            self.process_button.setToolTip("Traiter les fichiers importés")
        else:
            self.process_button.setEnabled(False)
            self.process_button.setStyleSheet("background-color: #d3d3d3; color: #808080;")
            
            if not has_filiere and not has_resultats:
                self.process_button.setToolTip("Importez d'abord un fichier filière et des fichiers résultats")
            elif not has_filiere:
                self.process_button.setToolTip("Importez d'abord un fichier filière")
            elif not has_resultats:
                self.process_button.setToolTip("Importez d'abord des fichiers résultats")
        
        # Bouton Stats (nécessite une année sélectionnée)
        if self.annee and has_filiere_select:
            self.stats_button.setEnabled(True)
            self.stats_button.setStyleSheet("background-color: lightyellow;")
            self.stats_button.setToolTip("Générer les statistiques")
        else:
            self.stats_button.setEnabled(False)
            self.stats_button.setStyleSheet("background-color: #d3d3d3; color: #808080;")
            self.stats_button.setToolTip("Sélectionnez d'abord une année")
        
        # Bouton Rapport (nécessite une année sélectionnée)
        if self.annee and has_filiere_select:
            self.report_button.setEnabled(True)
            self.report_button.setStyleSheet("background-color: lightblue;")
            self.report_button.setToolTip("Générer le rapport de certification")
        else:
            self.report_button.setEnabled(False)
            self.report_button.setStyleSheet("background-color: #d3d3d3; color: #808080;")
            self.report_button.setToolTip("Sélectionnez d'abord une année")
        
        # Bouton Notation (nécessite une filière sélectionnée)
        has_filiere_selected = hasattr(self, 'filiere_selectionnee') and self.filiere_selectionnee and \
                            self.filiere_selectionnee not in ["Toutes les filières","Aucune filière" ,"Aucune filière pour " + self.domaine_selectionne, 
                                                            "Erreur de chargement", "Sélectionnez d'abord une année"]
        
        if has_filiere_selected and self.annee:
            self.notation_button.setEnabled(True)
            self.notation_button.setStyleSheet("background-color: lightpink;")
            self.notation_button.setToolTip("Générer les notes des étudiants")
        else:
            self.notation_button.setEnabled(False)
            self.notation_button.setStyleSheet("background-color: #d3d3d3; color: #808080;")
            self.notation_button.setToolTip("Sélectionnez d'abord une année et une filière spécifique")
        
        # Bouton raffraîchir
        if not self.fichier_filiere and not self.fichiers_resultats:
            self.refresh_button.setEnabled(False)
        else:
            self.refresh_button.setEnabled(True)
        
        # Bouton Nettoyer la base de données
        if has_filiere_select:
            self.clean_button.setEnabled(True)
            self.clean_button.setStyleSheet("background-color: lightcoral;")
            self.clean_button.setToolTip("Nettoyer la base de données")
        else:
            self.clean_button.setEnabled(False)
            self.clean_button.setStyleSheet("background-color: #d3d3d3; color: #808080;")
            self.clean_button.setToolTip("Sélectionnez d'abord une année et une filière spécifique")

        # Mettre à jour le label de statut
        if can_process:
            files_info = f"Filière: ✅ | Résultats: {len(self.fichiers_resultats)} fichier(s) ✅"
        else:
            files_info = f"Filière: {'✅' if has_filiere else '❌'} | Résultats: {len(self.fichiers_resultats)} fichier(s) {'✅' if has_resultats else '❌'}"
        
        self.label_status.setText(files_info)
        
    def clear_files(self):
        """Réinitialise les fichiers importés"""
        self.fichier_filiere = None
        self.fichiers_resultats = []
        self.fichiers = []
        self.canvas.figure.clear()  # Effacer le graphique
        self.canvas.draw()  # Redessiner le canvas
        self.update_buttons_state()
        self.statusBar().showMessage("Fichiers réinitialisés", 2000)

    def add_legends_to_statistics(self):
        """Ajoute les légendes aux graphiques de statistiques après leur génération."""
        # Vérifications des données nécessaires
        competence_stats = getattr(self, "competence_stats", {})
        if not competence_stats:
            return

        if not hasattr(self, 'ax1') or not hasattr(self, 'ax2'):
            return

        try:
            # Dictionnaire des noms de compétences
            competences_name = {
                '1.1': 'Rechercher de l\'information',
                '1.2': 'Évaluer l\'information et ses sources',
                '1.3': 'Organiser et classer l\'information',
                '2.1': 'Interagir avec les outils numériques',
                '2.2': 'Partager et publier des informations',
                '2.3': 'Collaborer en ligne',
                '2.4': 'Participer aux réseaux sociaux',
                '3.1': 'Développer des documents textuels',
                '3.2': 'Créer des contenus multimédias',
                '3.3': 'Programmer',
                '3.4': 'Réaliser des projets techniques',
                '4.1': 'Protéger les données personnelles et la vie privée',
                '4.2': 'Sécuriser les équipements et les services',
                '4.3': 'Protéger la santé et le bien-être',
                '5.1': 'Résoudre des problèmes techniques',
                '5.2': 'Maîtriser les outils numériques et adapter les outils à ses besoins'
            }

            handles = []

            for i, (code, stats) in enumerate(competence_stats.items()):
                nom = competences_name.get(code, code)
                label = f" {code} : {nom}"
                patch = mpatches.Patch(color=f'C{i}', label=label)
                handles.append(patch)

            # Légende à droite du graphique
            self.ax1.legend(handles=handles,
                            loc='center left',
                            bbox_to_anchor=(1.02, 0.5),
                            fontsize=8,
                            title="Compétences")

            # Légende explicative pour boxplot
            boxplot_legend = (
                "Lecture du boxplot :\n"
                "• Ligne verte = Médiane\n"
                "• Boîte = Q1 à Q3 (50% central)\n"
                "• Moustaches = Étendue normale\n"
                "• Points = Valeurs aberrantes"
            )

            self.ax2.text(1.02, 0.7, boxplot_legend,
                        transform=self.ax2.transAxes,
                        fontsize=8,
                        verticalalignment='top',
                        bbox=dict(boxstyle="round,pad=0.4",
                                    facecolor="#f0f8ff",
                                    edgecolor="steelblue",
                                    alpha=0.85))

        except Exception as e:
            print(f"[ERREUR] Légende stats: {e}")
            traceback.print_exc()

        finally:
            self.canvas.draw()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())