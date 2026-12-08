"""Tournament View"""
from views.base_view import BaseView


class TournamentView(BaseView):
    """Display the tournament management menu."""

    def input_for_tournament(self):
        """Ask for tournament information and return a dictionary."""
        return {"name": self._ask_not_empty("Enter tournament name: "),
                "place": self._ask_not_empty("Enter tournament place: "),
                "description": self._ask_not_empty("Enter tournament description: "),
                "round_number_max": self._ask_for_number("Enter the number of rounds: ", 1)
                }

    def tournament_saved(self):
        """Print confirmation when a tournament has been added to the database."""
        print("The tournament has been created.")
