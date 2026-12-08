"""Main Controller"""
from views.main_menu_view import MainMenuView
from views.player_view import PlayerView
from views.tournament_view import TournamentView
from models.player import Player
from models.tournament import Tournament


class MainController:
    """Handle the main menu choice."""

    def __init__(self):
        """Create the controller with its main menu view."""
        self.main_menu_view = MainMenuView()
        self.player_view = PlayerView()
        self.tournament_view = TournamentView()

    def run(self):
        """Show the menu until the user quits."""
        while True:
            choice = self.main_menu_view.ask_choice()
            if choice == "1":
                new_player_data = self.player_view.input_for_player()
                new_player = Player(**new_player_data)
                new_player.save()
                self.player_view.player_saved()
            elif choice == "2":
                players_list = Player.load_all()
                self.player_view.show_players(players_list)
            elif choice == "3":
                players_list = Player.load_all()
                self.player_view.return_to_menu(players_list)
                self.player_view.show_players(players_list)
                user_input = self.player_view.select_player_number(0, len(players_list))
                if user_input != 0:
                    selected_player = players_list[user_input - 1]
                    modified_player_data = self.player_view.input_for_player()
                    modified_player = Player(**modified_player_data)
                    modified_player.model_id = selected_player.model_id
                    modified_player.save()
                    self.player_view.player_modified()
            elif choice == "4":
                players_list = Player.load_all()
                self.player_view.return_to_menu(players_list)
                self.player_view.show_players(players_list)
                user_input = self.player_view.select_player_number(0, len(players_list))
                if user_input != 0:
                    selected_player = players_list[user_input - 1]
                    selected_player.remove()
                    self.player_view.player_removed()
            elif choice == "5":
                new_tournament_data = self.tournament_view.input_for_tournament()
                new_tournament = Tournament(**new_tournament_data)
                new_tournament.save()
                self.tournament_view.tournament_saved()
            elif choice == "6":
                players_list = Player.load_all()
                tournaments_list = Tournament.load_all(players_list)
                self.tournament_view.show_tournaments(tournaments_list)
            elif choice == "0":
                break
            else:
                self.main_menu_view.show_invalid_choice()
