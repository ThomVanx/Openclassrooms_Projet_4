# CLAUDE.md – Gestionnaire de tournois d'échecs (projet 4 OpenClassrooms)

## Contexte
Programme console **hors ligne** pour gérer les tournois d'un club d'échecs.
Projet de formation : Tom apprend Python et la POO en le construisant lui-même.

## Mode de travail (le plus important)
- **Ne jamais écrire le code à la place de Tom**, sauf s'il le demande explicitement.
  Guider avec des questions, des indices et des retours sur ce qu'il propose.
- Avancer **un seul point à la fois**, avec des messages courts.
- Expliquer le *pourquoi* des corrections, pas seulement le *quoi*.
- **Chaque nouveau concept Python** (ex. : `lambda`, tuple, `key=`) est expliqué dès qu'il apparaît : à quoi il sert,
  comment lire sa syntaxe morceau par morceau, son équivalent avec ce que Tom connaît déjà, et ce que Python fait
  « en coulisses », étape par étape, sur un exemple.
- Expliquer un concept avec un **exemple concret sans rapport avec le projet**, et montrer son résultat
  expliqué (sans demander à Tom de l'exécuter). Tom l'applique ensuite lui-même dans son code.
- Avancer par **petites fonctionnalités complètes de bout en bout** (vue → contrôleur → modèle → sauvegarde),
  plutôt que de construire toutes les fondations avant le reste.
- Écrire les méthodes **dans l'ordre où les données circulent** (ex. : lire le fichier → obtenir le dictionnaire
  → le transformer en objet), jamais en commençant par une étape dont l'entrée n'existe pas encore.
- **Ne jamais faire écrire un appel à une méthode qui n'existe pas encore.** Pour des objets imbriqués
  (tournoi → tours → matchs), commencer par la plus petite brique, qui n'utilise que des choses existantes
  (ex. : `Match.from_dict`, puis `Round.from_dict`, puis la ligne dans `Tournament.from_dict`).
- **Demander confirmation avant de modifier un fichier du projet** :
  décrire le changement prévu et attendre son accord.
- À chaque relecture de code : **vérifier les docstrings** et rappeler d'en ajouter s'il en manque.
- À chaque commit : ajouter un récap au journal d'apprentissage
  (fait, difficultés et solutions, points à surveiller propres au commit).
- **Rédiger le message de chaque commit** quand Tom s'apprête à commiter : en français,
  un titre court (moins de 72 caractères) qui résume le changement principal, une ligne vide,
  puis une liste à puces des changements.
- **Garder ce fichier à jour** : dès qu'une décision change l'architecture, les modèles,
  le format des données ou les conventions, mettre à jour ce `CLAUDE.md` **directement, sans demander**
  (exception à la règle de confirmation), de préférence avant que Tom ne commite.

## Lancer le projet (Windows)
```
python -m venv env
.\env\Scripts\Activate.ps1        # ou env\Scripts\activate.bat dans cmd
pip install -r requirements.txt
python main.py
```

## Qualité du code
```
flake8                                                   # lit la config du fichier .flake8
flake8 --format=html --htmldir=flake8_rapport            # rapport exigé par la spec
```
- PEP 8, longueur de ligne maximale **119** (fichier `.flake8`).
- Le dépôt doit contenir `flake8_rapport/` sans erreur, un `README.md` et un `requirements.txt`.

## Architecture
Pattern **Modèle-Vue-Contrôleur** :
```
models/        # données et calculs, aucun affichage (pas de print)
views/         # affichage et saisie (print, input), aucune logique métier
  base_view.py        # BaseView : _ask_not_empty, _ask_for_number(question, minimum=0, maximum=None), return_to_menu
  main_menu_view.py   # MainMenuView : ask_choice(), show_invalid_choice()
  player_view.py      # PlayerView(BaseView) : saisie, liste numérotée, select_player_number, confirmations
  tournament_view.py  # TournamentView(BaseView) : saisie d'un tournoi, liste, sous-menu, tour, résultats, classement
  report_view.py      # ReportView(BaseView) : menu des rapports, show_tournament_dates, show_rounds
controllers/   # enchaîne les actions : appelle les vues, les modèles, la sauvegarde
  main_controller.py  # MainController : boucle du menu principal (run)
  report_controller.py # ReportController : sous-menu des 5 rapports de la spec (manage_report)
storage/       # lecture et écriture des fichiers JSON (write_json, read_json, read_all_json(folder))
data/          # fichiers de données générés (ignoré par git)
main.py        # point d'entrée : MainController().run() sous if __name__ == "__main__"
sandbox.py     # brouillon de tests manuels, hors programme final (ignoré par git)
```

## Modèles
- `BaseModel` (`models/base.py`) : classe parent de tous les modèles.
  Porte `model_id` (`str(uuid.uuid4())` généré seulement s'il n'est pas fourni) et un `to_dict()` de base.
  Chaque enfant appelle `super().__init__(model_id=model_id)` et réutilise `super().to_dict()` puis `update(...)`.
- `Player` : `last_name`, `first_name`, `birth_date`, `national_chess_id` (2 lettres + 5 chiffres, ex. AB12345).
- `Match` : un seul attribut `match_score`, un **tuple de deux listes** `([player, score], [player, score])`.
  Scores : victoire 1, défaite 0, nul 0.5. `set_match_score(winner)` reçoit un joueur ou `"draw"`.
- `Round` : `round_number`, `start_time` (automatique), `end_time` (rempli par `set_end_time()`), `match_list`.
  Le nom (« Round 1 ») est calculé par `get_round_name()`.
- `Tournament` : `name`, `place`, `description`, `round_number_max` (4 par défaut),
  `round_number_now` (0 par défaut), `start_time`, `end_time`, `player_list`, `round_list`.
  Méthodes : `add_player`, `calculate_player_score`, `opponents_played`, `next_round`, `set_end_time`.
- Tous les modèles ont un `model_id` et une méthode `to_dict()`.

## Vues et contrôleurs
- Le choix du menu reste un **texte** (`"1"`, `"2"`, `"0"`) : pas de `int()`, un `else` gère les saisies invalides.
- Une saisie vide est **redemandée** dans la vue (boucle `while`), jamais un `raise` qui ferait planter le programme.
- Un nombre est demandé avec `_ask_for_number` (`try` / `except ValueError`, limites min/max).
  La vue garantit un numéro valide : le contrôleur ne revérifie pas les limites.
- Les choix numérotés proposent `0. Return` pour revenir au menu.
- La vue renvoie un dictionnaire dont les clés sont les paramètres du modèle : le contrôleur fait `Player(**data)`.
- Les joueurs sont chargés une seule fois puis partagés (un même objet `Player` partout).

## Contrôleurs
- `MainController` : boucle du menu principal, délègue à `PlayerController` (choix 1-4) et `TournamentController` (5-7).
- `PlayerController` : actions sans boucle (add_player, show_player_list, change_player_info, remove_player).
- `TournamentController` : create_tournament, show_tournaments_list, select_tournament_from_list (charge les joueurs
  UNE fois et les transmet), manage_tournament(tournament, players_list) = sous-menu (voir, inscrire, désinscrire,
  lancer le tour suivant). Inscriptions bloquées dès que `round_number_now > 0`.
- `Tournament.sorted_players()` (mélange puis tri par points) et `Tournament.matchmaking()` : premier joueur restant
  associé au premier adversaire pas encore rencontré, plan B sinon. Sert pour tous les tours.
- `Tournament.current_round()`, `is_finished()`, `ranking()` (paires (joueur, points) triées par points puis nom).
- Résultats saisis match par match (`enter_round_result`), tour clos par `set_end_time`, tournoi clos et classement
  affiché après le dernier tour. `start_next_round` refuse si le tournoi est fini ou le tour en cours pas terminé.

## Décisions de conception
- **Une info à un seul endroit** : le score d'un joueur et ses adversaires sont *calculés* à partir des matchs, jamais stockés.
- Listes et valeurs par défaut : paramètre à `None`, puis remplacé dans `__init__` (jamais `[]` en valeur par défaut).
- Les objets `datetime` restent des `datetime` dans le programme ; conversion en texte (`isoformat()`) seulement à la sauvegarde.
- Erreurs de valeur : `raise ValueError(...)`, jamais un `return` de message ou un `print` dans un modèle.
- Docstrings partout (module, classe, méthode, `__init__` compris) : majuscule, point final ;
  une docstring de classe décrit ce que l'objet représente.

## Données JSON
- `data/players.json` : un seul fichier, la liste de tous les joueurs.
- `data/tournaments/<model_id>.json` : un fichier par tournoi, avec ses tours et ses matchs complets.
- Dans un tournoi ou un match, un joueur est référencé **par son `model_id`** uniquement.
- Les clés des dictionnaires portent **les mêmes noms que les paramètres des constructeurs**.
- Fichiers écrits en `utf-8`, avec `ensure_ascii=False` et `indent=4`.
- Les fichiers JSON sont mis à jour **à chaque modification** des données.

## Conventions de nommage
- Code **et textes affichés à l'utilisateur** en **anglais** (choix de Tom, pour pratiquer).
  Seuls les noms des tours restent « Round 1 », « Round 2 »… comme l'impose la spec.
- Noms en **anglais**, explicites. Une méthode = un verbe + ce sur quoi elle agit (`save_players`, `add_player`).
- Ne jamais réutiliser un nom de Python (`id`, `list`, `round`, `tuple`, `type`…).
- Variable de boucle sur un seul élément : `each_round`, `each_match`, `each_player`.
- Pas de `_` devant une méthode appelée depuis une autre classe (en Python, `_nom` = usage interne).
  Le `_` est réservé aux méthodes internes, comme `PlayerView._ask_not_empty`.
- Pas de getter inutile : un attribut se lit directement (`tournament.name`).

## Sauvegarde et chargement
- `Player.save()` : relit `players.json`, retire l'ancienne version du joueur, ajoute la nouvelle, réécrit.
- `Player.load_all()` : `@classmethod`, recrée les joueurs avec `cls(**data)`.
- `Tournament.save()` : écrit `data/tournaments/<model_id>.json` en entier.
- `Tournament.load_all(players)` : construit `players_by_id`, lit `read_all_json("tournaments")`,
  puis `cls.from_dict(tournament_data, players_by_id)` pour chaque dictionnaire.
- `Tournament.from_dict(data, players_by_id)` : dates avec `datetime.fromisoformat`, joueurs retrouvés par leur `model_id`.
  Les tours sont recréés avec `Round.from_dict`, qui recrée ses matchs avec `Match.from_dict`
  (joueurs retrouvés dans `players_by_id`, scores remis après le constructeur, même `model_id`).
- Affichage des dates : `strftime("%d/%m/%Y %H:%M")`.

## Fonctionnalités du menu principal
1. Ajouter un joueur · 2. Lister les joueurs · 3. Modifier un joueur · 4. Supprimer un joueur (`Player.remove()`)
5. Créer un tournoi · 6. Lister les tournois · 0. Quitter

## À venir
- README et rapport flake8-html (étape 9 du cours). Le cours détaillé est dans le doc « Projet 4 – Cours pour terminer ».
