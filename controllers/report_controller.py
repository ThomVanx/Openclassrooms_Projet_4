"""Report Controller"""
from views.report_view import ReportView
from views.tournament_view import TournamentView
from views.player_view import PlayerView
from models.player import Player
from models.tournament import Tournament


class ReportController:
    """Handle the report menu."""

    def __init__(self):
        """Create the Report controller."""
        self.report_view = ReportView()
        self.tournament_view = TournamentView()
        self.player_view = PlayerView()

    def _select_tournament(self, tournaments):
        """Select a tournament from tournament list."""
        self.tournament_view.show_tournaments(tournaments)
        self.tournament_view.go_back()
        user_input = self.tournament_view.select_tournament_number(0, len(tournaments))
        return tournaments[user_input - 1] if user_input != 0 else None

    def _sort_alphabetical(self, players):
        """Sort players in alphabetical order."""
        return sorted(players, key=lambda player: (player.last_name.lower(), player.first_name.lower()))

    def manage_report(self):
        """Manage the reports."""
        while True:
            player_list = Player.load_all()
            tournaments = Tournament.load_all(player_list)
            choice = self.report_view.ask_choice()
            if choice == 1:
                sorted_list = self._sort_alphabetical(player_list)
                self.player_view.show_players(sorted_list)
                self.report_view.press_enter_to_exit()
            elif choice == 2:
                self.tournament_view.show_tournaments(tournaments)
            elif choice == 3 or choice == 4 or choice == 5:
                chosen_tournament = self._select_tournament(tournaments)
                if not chosen_tournament:
                    continue
                if choice == 3:
                    self.report_view.show_tournament_dates(chosen_tournament)
                elif choice == 4:
                    tournament_player_list = chosen_tournament.player_list
                    sorted_list = self._sort_alphabetical(tournament_player_list)
                    self.player_view.show_players(sorted_list)
                    self.report_view.press_enter_to_exit()
                elif choice == 5:
                    self.report_view.show_rounds(chosen_tournament)
            elif choice == 0:
                break
