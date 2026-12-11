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

    def show_tournaments(self, tournaments):
        """Display a list of all the tournaments registered in the database with a number."""
        if not tournaments:
            print("No tournaments found.")
        else:
            print("Tournaments registered:")
            for number, tournament in enumerate(tournaments, start=1):
                print(f"{number}. {tournament.name} - {tournament.place} - "
                      f"{tournament.description} - {tournament.start_time.strftime('%d/%m/%Y %H:%M')}")

    def tournament_saved(self):
        """Print confirmation when a tournament has been added to the database."""
        print("The tournament has been created.")

    def select_tournament_number(self, minimum, maximum):
        """Ask for tournament number in tournament list."""
        return self._ask_for_number("Select tournament: ", minimum, maximum)

    def show_selected_tournament(self, tournament):
        """Display the tournament chosen by user."""
        print(f"Tournament: {tournament.name}")
