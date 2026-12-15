# Gestionnaire de tournois d'échecs

Programme en console, entièrement **hors ligne**, pour organiser les tournois d'un club d'échecs.
Il gère les joueurs du club, les tournois, la génération des paires à chaque tour, la saisie des résultats,
le classement et les rapports. Toutes les données sont sauvegardées dans des fichiers JSON.

Le projet suit le modèle de conception **Modèle-Vue-Contrôleur (MVC)**.

## Prérequis

- Python 3.10 ou plus récent
- Fonctionne sous Windows, macOS et Linux

## Installation

1. Cloner le dépôt, puis se placer dans le dossier du projet :

```
git clone https://github.com/ThomVanx/Openclassrooms_Projet_4.git
cd Openclassrooms_Projet_4
```

2. Créer un environnement virtuel :

```
python -m venv env
```

> Sous macOS et Linux, utiliser `python3` à la place de `python` si nécessaire.

3. Activer l'environnement virtuel :

- Windows (invite de commandes) :

```
env\Scripts\activate
```

- Windows (PowerShell) :

```
.\env\Scripts\Activate.ps1
```

- macOS et Linux :

```
source env/bin/activate
```

Une fois activé, `(env)` apparaît au début de la ligne du terminal.

4. Installer les dépendances :

```
pip install -r requirements.txt
```

## Lancement

Avec l'environnement virtuel activé, à la racine du projet :

```
python main.py
```

## Utilisation

Le programme se pilote entièrement au clavier : tapez le numéro d'une option puis appuyez sur Entrée.
Les textes affichés sont en anglais.

### Menu principal

| Option | Action |
|---|---|
| 1. Add player | Ajouter un joueur au club (nom, prénom, date de naissance, identifiant national d'échecs) |
| 2. List players | Afficher tous les joueurs du club |
| 3. Change player info | Modifier les informations d'un joueur |
| 4. Remove player | Supprimer un joueur du club |
| 5. Create tournament | Créer un tournoi (nom, lieu, description, nombre de tours) |
| 6. Show tournaments | Afficher tous les tournois |
| 7. Select tournament | Choisir un tournoi pour le gérer |
| 8. Reports | Afficher les rapports |
| 0. Quit | Quitter le programme |

### Gestion d'un tournoi (option 7)

| Option | Action |
|---|---|
| 1. Show registered players | Afficher les joueurs inscrits au tournoi |
| 2. Register player | Inscrire un joueur du club au tournoi |
| 3. Remove player | Désinscrire un joueur du tournoi |
| 4. Start next round | Lancer le tour suivant et générer les paires |
| 5. Enter round result | Saisir le résultat de chaque match du tour en cours |
| 6. Ranking | Afficher le classement du tournoi |
| 0. Return | Revenir au menu principal |

### Déroulé d'un tournoi

1. Ajouter les joueurs au club (option 1 du menu principal).
2. Créer un tournoi (option 5). Le nombre de tours est de 4 par défaut.
3. Sélectionner le tournoi (option 7), puis y inscrire les joueurs. Il faut un **nombre pair** de joueurs.
4. Lancer le premier tour : les joueurs sont mélangés au hasard puis associés deux par deux.
5. À la fin des matchs, saisir les résultats : victoire de l'un des joueurs (1 point), défaite (0 point)
   ou match nul (0,5 point chacun). Le tour est alors terminé.
6. Lancer le tour suivant : les joueurs sont classés selon leurs points, puis associés en évitant
   autant que possible qu'ils rejouent contre un adversaire déjà rencontré.
7. Après le dernier tour, le tournoi est clôturé et le classement final s'affiche.

Une fois le premier tour lancé, il n'est plus possible de modifier les inscriptions.
Un nouveau tour ne peut être lancé que lorsque tous les résultats du tour en cours ont été saisis.

### Rapports (option 8)

1. Liste de tous les joueurs, par ordre alphabétique
2. Liste de tous les tournois
3. Nom et dates d'un tournoi
4. Liste des joueurs d'un tournoi, par ordre alphabétique
5. Liste des tours d'un tournoi et de leurs matchs

## Données

Les données sont enregistrées automatiquement, à chaque modification, dans le dossier `data/` :

- `data/players.json` : tous les joueurs du club ;
- `data/tournaments/` : un fichier par tournoi, avec ses tours et ses matchs.

Le programme recharge ces fichiers à chaque lancement : un tournoi interrompu peut être repris là où il s'était arrêté.

## Structure du projet

```
main.py          Point d'entrée du programme
models/          Modèles : joueur, match, tour, tournoi
views/           Vues : affichage et saisie dans la console
controllers/     Contrôleurs : enchaînement des actions
storage/         Lecture et écriture des fichiers JSON
flake8_rapport/  Rapport flake8 au format HTML
```

## Qualité du code : générer un rapport flake8

Le code respecte la PEP 8, avec une longueur de ligne maximale de 119 caractères
(configuration dans le fichier `.flake8`).

Pour générer un nouveau rapport, avec l'environnement virtuel activé, à la racine du projet :

```
flake8 --format=html --htmldir=flake8_rapport
```

Le rapport est créé dans `flake8_rapport/index.html` : ouvrez ce fichier dans un navigateur pour le consulter.
