"""Main Controller"""
from views.main_menu_view import MainMenuView
from controllers.player_controller import PlayerController
from controllers.tournament_controller import TournamentController
from controllers.report_controller import ReportController


class MainController:
    """Handle the main menu choice."""

    def __init__(self):
        """Create the controller with its main menu view."""
        self.player_controller = PlayerController()
        self.tournament_controller = TournamentController()
        self.main_menu_view = MainMenuView()
        self.report_controller = ReportController()

    def run(self):
        """Show the main menu until the user quits."""
        while True:
            choice = self.main_menu_view.ask_choice()
            self.main_menu_view.blank()
            if choice == 1:
                self.player_controller.add_player()
            elif choice == 2:
                self.player_controller.show_player_list()
            elif choice == 3:
                self.player_controller.change_player_info()
            elif choice == 4:
                self.player_controller.remove_player()
            elif choice == 5:
                self.tournament_controller.create_tournament()
            elif choice == 6:
                self.tournament_controller.show_tournaments_list()
            elif choice == 7:
                self.tournament_controller.select_tournament_from_list()
            elif choice == 8:
                self.report_controller.manage_report()
            elif choice == 0:
                break
