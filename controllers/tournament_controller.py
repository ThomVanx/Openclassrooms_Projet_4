"""Tournament controller"""
from views.tournament_view import TournamentView
from views.player_view import PlayerView
from models.tournament import Tournament
from models.player import Player


class TournamentController:
    """Handle the tournament menu."""

    def __init__(self):
        """Create the controller with the tournament view."""
        self.tournament_view = TournamentView()
        self.player_view = PlayerView()

    def create_tournament(self):
        """Create a tournament with user input."""
        new_tournament_data = self.tournament_view.input_for_tournament()
        new_tournament = Tournament(**new_tournament_data)
        new_tournament.save()
        self.tournament_view.blank()
        self.tournament_view.tournament_saved()

    def show_tournaments_list(self):
        """Display the list of all tournaments created in the database."""
        players_list = Player.load_all()
        tournaments_list = Tournament.load_all(players_list)
        self.tournament_view.show_tournaments(tournaments_list)
        self.tournament_view.press_enter_to_exit()

    def select_tournament_from_list(self):
        """Select a tournament from the tournament list to manage with the manage_tournament method."""
        while True:
            players_list = Player.load_all()
            tournaments_list = Tournament.load_all(players_list)
            self.tournament_view.show_tournaments(tournaments_list)
            self.tournament_view.go_back()
            user_input = self.tournament_view.select_tournament_number(0, len(tournaments_list))
            self.tournament_view.blank()
            if user_input != 0:
                selected_tournament = tournaments_list[user_input - 1]
                self.manage_tournament(selected_tournament, players_list)
            else:
                break

    def register_player(self, tournament, players_list):
        """Register a player in the tournament."""
        if tournament.round_number_now == 0:
            unregistered_player_list = [player for player in players_list if player not in tournament.player_list]
            self.player_view.show_players(unregistered_player_list)
            self.tournament_view.go_back()
            user_input = self.player_view.select_player_number(0, len(unregistered_player_list))
            if user_input != 0:
                selected_player = unregistered_player_list[user_input - 1]
                tournament.add_player(selected_player)
                tournament.save()
                self.player_view.player_registered_tournament()
        else:
            self.tournament_view.cannot_manage_players()

    def unregister_player(self, tournament):
        """Unregister a player from the tournament."""
        if tournament.round_number_now == 0:
            self.player_view.show_players(tournament.player_list)
            self.tournament_view.go_back()
            user_input = self.player_view.select_player_number(0, len(tournament.player_list))
            if user_input != 0:
                tournament.remove_player(user_input - 1)
                tournament.save()
                self.player_view.player_unregistered_tournament()
        else:
            self.tournament_view.cannot_manage_players()

    def start_next_round(self, tournament):
        """Start the next round of the tournament."""
        if tournament.is_finished():
            self.tournament_view.show_finished()
            self.tournament_view.show_ranking(tournament.ranking())
            return
        current_round = tournament.current_round()
        if current_round and not current_round.end_time:
            self.tournament_view.show_round_not_finished()
        elif tournament.player_number_odd():
            self.tournament_view.player_number_odd()
        elif len(tournament.player_list) == 0:
            self.player_view.show_players(tournament.player_list)
        else:
            tournament.next_round()
            tournament.round_list[-1].match_list = tournament.matchmaking()
            tournament.save()
            self.tournament_view.show_round_info(tournament)

    def manage_tournament(self, tournament, players_list):
        """Manage the selected tournament."""
        while True:
            choice = self.tournament_view.ask_choice(tournament)
            self.tournament_view.blank()
            if choice == 1:
                self.player_view.show_players(tournament.player_list)
                self.player_view.press_enter_to_exit()
            elif choice == 2:
                self.register_player(tournament, players_list)
            elif choice == 3:
                self.unregister_player(tournament)
            elif choice == 4:
                self.start_next_round(tournament)
            elif choice == 5:
                self.enter_round_result(tournament)
            elif choice == 6:
                self.tournament_view.show_ranking(tournament.ranking())
            elif choice == 0:
                break

    def enter_round_result(self, tournament):
        """Manage the match result."""
        current_round = tournament.current_round()
        if not current_round:
            self.tournament_view.show_no_round_started()
            return
        if current_round.end_time:
            self.tournament_view.show_round_finished()
            return
        for each_match in current_round.match_list:
            choice = self.tournament_view.ask_match_result(each_match)
            if choice == 1:
                each_match.set_match_score(each_match.match_score[0][0])
            elif choice == 2:
                each_match.set_match_score(each_match.match_score[1][0])
            elif choice == 3:
                each_match.set_match_score("draw")
            elif choice == 0:
                return
            tournament.save()
        current_round.set_end_time()
        tournament.save()
        self.tournament_view.show_round_finished()
        if tournament.is_finished():
            tournament.set_end_time()
            tournament.save()
            self.tournament_view.show_finished()
            self.tournament_view.show_ranking(tournament.ranking())
