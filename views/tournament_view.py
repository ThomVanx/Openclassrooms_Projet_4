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
        self.return_to_menu()

    def tournament_saved(self):
        """Print confirmation when a tournament has been added to the database."""
        print("The tournament has been created.")
        self.blank()

    def select_tournament_number(self, minimum, maximum):
        """Ask for tournament number in tournament list."""
        return self._ask_for_number("Select tournament: ", minimum, maximum)

    def cannot_manage_players(self):
        """Print a message when the user tries to manage players when tournament has begun."""
        print("The tournament has already begun, can't manage players anymore.")
        self.blank()

    def player_number_odd(self):
        """Print a message when the number of player in player list is odd."""
        print("The number of players must be even to start the tournament.")
        self.blank()

    def show_round_info(self, tournament):
        """Print the current round information."""
        current_round = tournament.current_round()
        print(current_round.get_round_name())
        for each_match in current_round.match_list:
            player1 = each_match.match_score[0][0]
            player2 = each_match.match_score[1][0]
            print(f"{player1.last_name} {player1.first_name} against {player2.last_name} {player2.first_name}")
        self.blank()

    def show_no_round_started(self):
        """Print a message if no round has started."""
        print("No round has started yet.")
        self.blank()

    def show_round_finished(self):
        """Print a message when the round is finished."""
        print("Round finished.")
        self.blank()

    def show_round_not_finished(self):
        """Print a message when the round is not finished."""
        print("Round not finished.")
        self.blank()

    def ask_choice(self, tournament):
        """Display the tournament menu choices and ask for choice."""
        print(f"Tournament: {tournament.name}")
        print("1. Show registered players")
        print("2. Register player")
        print("3. Remove player")
        print("4. Start next round")
        print("5. Enter round result")
        print("6. Ranking")
        print("0. Return")
        self.blank()
        return self._ask_for_number("Select an option: ", 0, 6)

    def ask_match_result(self, match):
        """Ask the result of a match."""
        player1 = match.match_score[0][0]
        player2 = match.match_score[1][0]
        print(f"{player1.last_name} {player1.first_name} against {player2.last_name} {player2.first_name}")
        print()
        print(f"1. {player1.last_name} {player1.first_name}")
        print(f"2. {player2.last_name} {player2.first_name}")
        print("3. Draw")
        print("0. Return")
        return self._ask_for_number("Winner: ", 0, 3)

    def show_finished(self):
        """Display a message when the tournament is finished"""
        print("The tournament is finished.")
        self.blank()

    def show_ranking(self, rankings):
        """Display the players scores and ranks."""
        print("---RANKING---")
        for number, ranking in enumerate(rankings, start=1):
            print(f"{number}. {ranking[0].last_name} {ranking[0].first_name}: {ranking[1]:g}")
        self.blank()
        self.press_enter_to_exit()
