"""Player View"""


class PlayerView:
    """Display the player registration menu."""

    def _ask_not_empty(self, question):
        """Ask a question until the user gives a non-empty answer."""
        answer = input(question)
        while not answer:
            print("This field cannot be empty.")
            answer = input(question)
        return answer

    def input_for_player(self):
        """Ask for the player information and return it in a dictionary."""
        return {
            "last_name": self._ask_not_empty("Enter player's last name: "),
            "first_name": self._ask_not_empty("Enter player's first name: "),
            "birth_date": self._ask_not_empty("Enter player's birth date: "),
            "national_chess_id": self._ask_not_empty("Enter player's national chess ID: "),
        }

    def player_saved(self):
        """Print confirmation when a player had been added to the database."""
        print("Player registered.")

    def show_players(self, players):
        """Display a list of all the players registered in the database with a number."""
        if not players:
            print("No players registered")
        else:
            for number, player in enumerate(players, start=1):
                print(f"{number}. {player.last_name} - {player.first_name} - "
                      f"{player.birth_date} - {player.national_chess_id}")
