"""Tournament controller"""
from views.tournament_view import TournamentView
from models.tournament import Tournament
from models.player import Player


class TournamentController:
    """Handle the tournament menu."""

    def __init__(self):
        """Create the controller with the tournament view."""
        self.tournament_view = TournamentView()

    def create_tournament(self):
        """Create a tournament with user input."""
        new_tournament_data = self.tournament_view.input_for_tournament()
        new_tournament = Tournament(**new_tournament_data)
        new_tournament.save()
        self.tournament_view.tournament_saved()

    def show_tournaments_list(self):
        """Display the list of all tournaments created in the database."""
        players_list = Player.load_all()
        tournaments_list = Tournament.load_all(players_list)
        self.tournament_view.show_tournaments(tournaments_list)

    def select_tournament_from_list(self):
        """Select a tournament from the tournament list to manage with the manage_tournament method."""
        players_list = Player.load_all()
        tournaments_list = Tournament.load_all(players_list)
        self.tournament_view.return_to_menu(tournaments_list)
        self.tournament_view.show_tournaments(tournaments_list)
        user_input = self.tournament_view.select_tournament_number(0, len(tournaments_list))
        if user_input != 0:
            selected_tournament = tournaments_list[user_input - 1]
            self.tournament_view.show_selected_tournament(selected_tournament)
            self.manage_tournament(selected_tournament)

    def manage_tournament(self, tournament):
        """Manage the selected tournament."""
        pass
