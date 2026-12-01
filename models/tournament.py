"""Tournament"""
from datetime import datetime
from models.round import Round
import uuid


class Tournament:

    def __init__(self,
                 name: str,
                 place: str,
                 description: str,
                 round_number_max: int = 4,
                 round_number_now: int = 0,
                 start_time: datetime = None,
                 end_time: datetime = None,
                 player_list: list = None,
                 round_list: list = None,
                 tournament_id: str = None
                 ):
        self.name = name
        self.place = place
        self.description = description
        self.round_number_max = round_number_max
        self.round_number_now = round_number_now
        self.start_time = start_time if start_time is not None else datetime.now()
        self.end_time = end_time
        self.player_list = player_list if player_list is not None else []
        self.round_list = round_list if round_list is not None else []
        self.tournament_id = tournament_id if tournament_id is not None else str(uuid.uuid4())

    def add_player(self, player):
        self.player_list.append(player)

    def calculate_player_score(self, player):
        player_score = 0
        for each_round in self.round_list:
            for each_match in each_round.match_list:
                if each_match.match_result[0][0] == player:
                    player_score += each_match.match_result[0][1]
                elif each_match.match_result[1][0] == player:
                    player_score += each_match.match_result[1][1]

        return player_score

    def opponents_played(self, player):
        opponents = []
        for each_round in self.round_list:
            for each_match in each_round.match_list:
                if each_match.match_result[0][0] == player:
                    opponents.append(each_match.match_result[1][0])
                if each_match.match_result[1][0] == player:
                    opponents.append(each_match.match_result[0][0])

        return opponents

    def next_round(self):
        if self.round_number_now < self.round_number_max:
            self.round_number_now += 1
            self.round_list.append(Round(self.round_number_now))
        else:
            raise ValueError("Impossible d'ajouter un nouveau tour, le tournoi est terminé")

    def set_end_time(self):
        self.end_time = datetime.now()

    def to_dict(self):
        start_time_to_str = self.start_time.isoformat()
        end_time_to_str = self.end_time.isoformat() if self.end_time is not None else None
        players_to_list = [each_player.national_chess_id for each_player in self.player_list]
        rounds_to_list = [each_round.to_dict() for each_round in self.round_list]
        return {"name": self.name,
                "place": self.place,
                "description": self.description,
                "round_number_max": self.round_number_max,
                "round_number_now": self.round_number_now,
                "start_time": start_time_to_str,
                "end_time": end_time_to_str,
                "player_list": players_to_list,
                "round_list": rounds_to_list,
                "tournament_id": self.tournament_id}
