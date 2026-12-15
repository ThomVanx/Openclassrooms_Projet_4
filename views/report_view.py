"""Report View"""

from views.base_view import BaseView


class ReportView(BaseView):
    """Display the report view menu."""

    def show_tournament_dates(self, tournament):
        """Display the tournament name and start and end time."""
        print(f"Tournament: {tournament.name}")
        print(f"Start: {tournament.start_time.strftime('%d/%m/%Y %H:%M')}")
        print(f"End: {tournament.end_time.strftime('%d/%m/%Y %H:%M') if tournament.end_time else 'In progress'}")

    def show_rounds(self, tournament):
        """Display all the tournament rounds and matches with their results."""
        if not tournament.round_list:
            print("No round played yet")
            return
        for each_round in tournament.round_list:
            round_name = each_round.get_round_name()
            start_time = each_round.start_time.strftime('%d/%m/%Y %H:%M')
            end_time = each_round.end_time.strftime('%d/%m/%Y %H:%M') if each_round.end_time else 'In progress'
            print(f"{round_name} - ({start_time} - {end_time})")
            for each_match in each_round.match_list:
                player1 = each_match.match_score[0][0]
                player2 = each_match.match_score[1][0]
                player1_str = f"  {player1.last_name} {player1.first_name} ({each_match.match_score[0][1]:g})"
                player2_str = f"  {player2.last_name} {player2.first_name} ({each_match.match_score[1][1]:g})"
                print(f"{player1_str} VS {player2_str}")

    def ask_choice(self):
        """Display the reports menu and its choices."""
        print("--- REPORTS ---")
        print("1. All players (alphabetical)")
        print("2. All tournaments")
        print("3. Tournament name and dates")
        print("4. Tournament players (alphabetical)")
        print("5. Tournament rounds and matches.")
        self.go_back()
        self.blank()
        return self._ask_for_number("Select an option: ", 0, 5)
