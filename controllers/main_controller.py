"""Main Controller"""
from views.main_menu_view import MainMenuView
from views.player_view import PlayerView
from models.player import Player


class MainController:
    """Handle the main menu choice."""

    def __init__(self):
        """Create the controller with its main menu view."""
        self.main_menu_view = MainMenuView()
        self.player_view = PlayerView()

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
            elif choice == "0":
                break
            else:
                self.main_menu_view.show_invalid_choice()
