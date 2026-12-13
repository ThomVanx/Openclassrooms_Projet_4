"""Player View"""
from views.base_view import BaseView


class PlayerView(BaseView):
    """Display the player management menu."""

    def input_for_player(self):
        """Ask for the player information and return it in a dictionary."""
        return {
            "last_name": self._ask_not_empty("Enter player's last name: "),
            "first_name": self._ask_not_empty("Enter player's first name: "),
            "birth_date": self._ask_not_empty("Enter player's birth date: "),
            "national_chess_id": self._ask_not_empty("Enter player's national chess ID: "),
        }

    def show_players(self, players):
        """Display a list of all the players registered in the database with a number."""
        if not players:
            print("No player in the list.")
            self.blank()
        else:
            print("Player list:")
            for number, player in enumerate(players, start=1):
                print(f"{number}. {player.last_name} - {player.first_name} - "
                      f"{player.birth_date} - {player.national_chess_id}")
            self.blank()

    def select_player_number(self, minimum, maximum):
        """Ask for player number in player list"""
        return self._ask_for_number("Select player: ", minimum, maximum)

    def player_saved(self):
        """Print confirmation when a player has been added to the database."""
        print("Player registered.")
        self.blank()

    def player_modified(self):
        """Print confirmation when a player has been modified in database."""
        print("Player information updated.")
        self.blank()

    def player_removed(self):
        """Print confirmation when a player has been removed from the database."""
        print("Player removed.")
        self.blank()

    def player_registered_tournament(self):
        """Print confirmation when a player is registered for a tournament."""
        print("Player registered for this tournament.")
        self.blank()

    def player_unregistered_tournament(self):
        """Print confirmation when a player is unregistered from a tournament."""
        print("Player unregistered.")
        self.blank()
