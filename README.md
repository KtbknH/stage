# Outil de gestion et d'analyse des résultats de certification PIX

**Encadrant :** D. Fournier

## PIX

La certification Pix est un dispositif français qui permet d'évaluer et de certifier les compétences numériques des
individus. Elle est reconnue par l'État et les entreprises, et elle est souvent utilisée dans le cadre scolaire,
professionnel ou personnel pour attester des compétences numériques.

Les compétences sont évaluées à travers des tests en ligne, et les résultats sont présentés sous forme de score sur
1024 points, accompagné d'un profil de compétences détaillé.

## Description du référentiel de compétences

Le référentiel de compétences Pix est composé de 16 compétences, il est structuré en cinq grands domaines, chacun associé
à plusieurs compétences spécifiques liées aux usages du numérique. En voici un aperçu détaillé :

### 1. Information et données
1. Rechercher de l'information
1. Évaluer l'information et ses sources
1. Organiser et classer l'information
1. Traiter les données

### 2. Communication et collaboration
1. Interagir avec les outils numériques
1. Partager et publier des informations
1. Collaborer en ligne
1. Participer aux réseaux sociaux

### 3. Création de contenu
1. Développer des documents textuels
1. Créer des contenus multimédias
1. Programmer
1. Réaliser des projets techniques

### 4. Protection et sécurité
1. Protéger les données personnelles et la vie privée
1. Sécuriser les équipements et les services
1. Protéger la santé et le bien-être
1. Protéger l'environnement

### 5. Environnement numérique
1. Résoudre des problèmes techniques
1. Maîtriser les outils numériques
Adapter les outils à ses besoins
1. Automatiser des tâches


## Certifications et résultats

Les épreuves de certification sont organisées en session (une date, un horaire, une salle). Les résultats sont transmis
sous forme de fichier CSV détaillant pour chaque candidat les résultats obtenus sous forme d'un score global (entre 0 et 1024) et, pour chacune des 16 compétences d'un niveau (entre 0 et 8) comme dans l'exemple suivant :
    NuméroCertification, Prénom, Nom, DateNaissance, LieuNaissance, Identifiant, Statut, ScorePix, 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 4.1, 4.2, 4.3, 5.1, 5.2, Session
    6850096, XXXXX, XXXXX, XX/XX/XXXX, XXXXX, XXXXXXXX, Validée, 377, 4, 4, 3, 4, 4, 4, 4, 3, 3, 3, 3, 3, 4, 3, 4, 4, 535976

Les compétences sont identifiées par un numéro de domaine et un numéro de compétence ainsi la compétence "Collaborer en ligne" est identifié par 2.3

## Objectif du stage

Ce stage a pour objectif de créer un logiciel permettant de gérer le stockage des résultats et proposer les
outils permettant de générer des statistiques et des graphiques illustrant les résultats des épreuves de certification 
de notre université. Le choix de la nature de l'application, de l'environnement et du langage de programmation n'est 
pas contraint.

À l'issu du stage, on veut être en mesure de produire les informations de la forme : score moyen obtenu par filière,
niveau moyen obtenu par compétence, etc... Tous ces indicateurs devant être produits à n'importe quelle granularité : année,
filière, domaine, compétences, ... et permettre de visualiser leurs évolutions pluriannuelles.
Idéalement, l'ensemble des résultats obtenus devront être intégré dans un document synthétique généré automatiquement.

Pour résumer voici les principaux points à réaliser :

* Traitement et stockage des résultats
* Production de statistiques
* Production de graphiques associés aux statistiques
* Génération automatique de documents de synthèse


# Point avancement 23 avril  et Feuille de route jusqu'au 2 mai

Gestion des résultats depuis 2022

A fournir par année universitaire depuis 2021-2022 (4eme année)

* liste numEtudiant-Filiere
* fichiers résultats anonymisés

En attendant : générer des fichiers aléatoires avec quelques dizaines d'étudiants par promo
Les étudiants auront un numéro commençant par 1000 pour ne pas risquer de conflit avec 
des étudiants réels déjà référencés.

## Modélisation de l'appli

Que fait l'utilisateur ?

* fourni les fichiers numEtudiant-Filière-AnnéeUniversitaire
  * où/comment les stocker ?
  * format ?
* Reçoit les fichiers de résultats
  * produire une version pour la scolarité (enlever Date de naissance; Lieu de naissance)
  * produire une version anonyme pour stats et indicateurs (enlever Prénom; Nom; Date de naissance; Lieu de naissance)
  * Combien de fichiers par filière ? 
  * où/comment les stocker ?
* Stats et Indicateurs à produire
  * à déterminer (j'attends des propositions)
  * format des résultats (tableaux, graphiques, ... ?)
* Interface utilisateur
  * ligne de commandes/interface graphique/web ???
* Notation
  * Adapter un algo de notation à associer aux résultats
* Planning du 24/04 au 10/05
  * Répondre à chaque item ci-dessus avec un résumé des choix actions faites pour chacun d'eux.

## Utilisation 

L'utilisateur doit faire ce qui suit pour la bonne marche de l'application :

* fournir les fichiers de résultats numEtudiant-Filière-AnnéeUniversitaire et doit contenir tout les etudiants de passage de l'année:
  * le fichier doit être nommé "liste_NumEudiant_filiere" est depose dans le dossier "data/anneePassage/filiere" exemle:
    * data/**2022/filiere**
  * le fichier doit contenir les colonnes suivantes :
    * idetud 
    * filiereetud
    * AnneeUniversitaire
  * les fichiers anonymisés sont stockés dans le dossier "data/annneePassage/NomUFR" exemple pour l'UFR de informatique :
    * data/**2022/ST**
  * fournir les fichiers doit être sous format CSV

* Reçoit les fichiers de résultats
  * l'interface utilisateur permetra de choisir grace a un Menu le type de fichier a generer c'est à dire :
    * Un Menu avec les fichiers non anonymisés qui pourra fournir : 
      * fichier de résultats anonymisés pour la scolarité
      * fichier de résultats anonymisés pour les stats et indicateurs 
    * Un Menu avec les fichiers anonymisés qui pourra fournir :
      * Produire les stats et indicateurs directement
  * On pourra mettre autant des fichier CSV que contient le dossier de l'année de passage
  * Stats et Indicateurs à produire
    * à déterminer (j'attends des propositions) ???
    * le format des resultats sera sous forme de tableau et graphique 
  * Interface utilisateur
    * interface graphique
     **L'idée y est mais je ne sais pas si c'est la meilleure solution**
  * Notation
    * l'interface utilisateur va permettre de choisir le type de notation a appliquer sur les résultats
  * Execution du programme
    *  le fichier **run.sh** pour executer le programme(toujours l'executer pour tout lancer)

## Recommandations et précautions d’utilisation

Il est fortement déconseillé d’effectuer des actions non prévues par l’interface ou de modifier directement les fichiers du système sans connaissance préalable du fonctionnement global. Toute erreur ou manipulation inappropriée peut entraîner un dysfonctionnement ou un arrêt brutal du programme.

Dans le cas où l’application semble se bloquer (ex. boucle infinie, gel de l’interface), il est recommandé de procéder à une interruption manuelle via le terminal en appuyant sur la combinaison de touches :

   **Ctrl + C**

Cette commande permet d’interrompre proprement l’exécution du script en cours.
Ne pas faire :

   * Ne pas fermer brutalement le terminal pendant un traitement (ex. génération de rapport ou import de données).

   * Ne pas modifier directement la base de données SQLite sans passer par l’application.

   * Ne pas importer des fichiers non conformes aux formats attendus (.csv bien structurés).

   * Ne pas lancer plusieurs fois le même fichier de résultats sans nettoyage préalable, afin d’éviter les doublons.

   * De conseiler de ceci -> " CertificationPix" pour les fichiers de résultats, afin de garder une cohérence dans le nommage et l'organisation des données.

   * Ne pas mettre des "" dans les resultats des fichiers CSV appart l'entête, car cela pourrait entraîner des erreurs de parsing lors de l'importation des données.

Ces précautions garantissent un fonctionnement optimal du programme et évitent la corruption des données.

## TODO liste

* Faire une legende pour les graphiques en donnant le nom de la compétence et le niveau
* Ajouter une legende pour expliquer le bloxplot de stats en donnant (moyenne, mediane, min, max, quartiles)
* distinguer les stats globales et les stats par filiere
* donne le nombre d'étudiants par compétence