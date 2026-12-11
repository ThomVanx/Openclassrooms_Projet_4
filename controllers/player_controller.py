"""Player Controller"""
from views.player_view import PlayerView
from models.player import Player


class PlayerController:
    """Handle the player part of the menu."""

    def __init__(self):
        """Create the player controller."""
        self.player_view = PlayerView()

    def add_player(self):
        """Add a player to the player list."""
        new_player_data = self.player_view.input_for_player()
        new_player = Player(**new_player_data)
        new_player.save()
        self.player_view.player_saved()

    def show_player_list(self):
        """Show the player list."""
        players_list = Player.load_all()
        self.player_view.show_players(players_list)
        self.player_view.press_enter_to_exit()

    def change_player_info(self):
        """Change the selected player information."""
        players_list = Player.load_all()
        self.player_view.show_players(players_list)
        self.player_view.return_to_menu()
        user_input = self.player_view.select_player_number(0, len(players_list))
        self.player_view.blank()
        if user_input != 0:
            selected_player = players_list[user_input - 1]
            modified_player_data = self.player_view.input_for_player()
            modified_player = Player(**modified_player_data)
            modified_player.model_id = selected_player.model_id
            modified_player.save()
            self.player_view.player_modified()

    def remove_player(self):
        """Remove the selected player from player list."""
        players_list = Player.load_all()
        self.player_view.show_players(players_list)
        self.player_view.return_to_menu()
        user_input = self.player_view.select_player_number(0, len(players_list))
        self.player_view.blank()
        if user_input != 0:
            selected_player = players_list[user_input - 1]
            selected_player.remove()
            self.player_view.player_removed()
