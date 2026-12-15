"""Tournament"""
import random
from datetime import datetime

from models.round import Round
from models.base import BaseModel
from models.match import Match
from storage.json_storage import write_json, read_all_json


class Tournament(BaseModel):
    """A tournament with rounds of matches and players."""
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
                 model_id: str = None
                 ):
        """Create the tournament with unique id, name, place, description, number of rounds, start and end time,
           list of players and list of rounds."""
        super().__init__(model_id=model_id)
        self.name = name
        self.place = place
        self.description = description
        self.round_number_max = round_number_max
        self.round_number_now = round_number_now
        self.start_time = start_time if start_time is not None else datetime.now()
        self.end_time = end_time
        self.player_list = player_list if player_list is not None else []
        self.round_list = round_list if round_list is not None else []

    def add_player(self, player):
        """Add a player to the player list."""
        self.player_list.append(player)

    def remove_player(self, player_index):
        """Remove a player from player list with his index in the list."""
        self.player_list.pop(player_index)

    def player_number_odd(self):
        """Return True if there's an odd number of players."""
        return len(self.player_list) % 2 != 0

    def calculate_player_score(self, player):
        """Calculate a player's score from all the rounds."""
        player_score = 0
        for each_round in self.round_list:
            for each_match in each_round.match_list:
                if each_match.match_score[0][0] == player:
                    player_score += each_match.match_score[0][1]
                elif each_match.match_score[1][0] == player:
                    player_score += each_match.match_score[1][1]

        return player_score

    def opponents_played(self, player):
        """Return a list of opponents the player has already played against."""
        opponents = []
        for each_round in self.round_list:
            for each_match in each_round.match_list:
                if each_match.match_score[0][0] == player:
                    opponents.append(each_match.match_score[1][0])
                if each_match.match_score[1][0] == player:
                    opponents.append(each_match.match_score[0][0])

        return opponents

    def next_round(self):
        """Update the current round number. Raise an error if the limit of rounds has been reached."""
        if self.round_number_now < self.round_number_max:
            self.round_number_now += 1
            self.round_list.append(Round(self.round_number_now))
        else:
            raise ValueError("Impossible d'ajouter un nouveau tour, le tournoi est terminé")

    def current_round(self):
        """Return the current round or None if no round has started."""
        return self.round_list[-1] if self.round_list else None

    def is_finished(self):
        """Return True or False whether the tournament is finished or not."""
        current_round = self.current_round()
        if self.round_number_now == self.round_number_max and current_round and current_round.end_time:
            return True
        else:
            return False

    def ranking(self):
        """Return a list of player with their score, ranked from high to low."""
        scores = [(each_player, self.calculate_player_score(each_player)) for each_player in self.player_list]
        return sorted(scores, key=lambda pair: (-pair[1], pair[0].last_name))

    def set_end_time(self):
        """Set the end time of the tournament."""
        self.end_time = datetime.now()

    def to_dict(self):
        """Convert tournament information into a dictionary."""
        result = super().to_dict()
        start_time_to_str = self.start_time.isoformat()
        end_time_to_str = self.end_time.isoformat() if self.end_time is not None else None
        players_to_list = [each_player.model_id for each_player in self.player_list]
        rounds_to_list = [each_round.to_dict() for each_round in self.round_list]
        result.update({"name": self.name,
                       "place": self.place,
                       "description": self.description,
                       "round_number_max": self.round_number_max,
                       "round_number_now": self.round_number_now,
                       "start_time": start_time_to_str,
                       "end_time": end_time_to_str,
                       "player_list": players_to_list,
                       "round_list": rounds_to_list})
        return result

    def save(self):
        """Save tournament information in a json file using model_id as name."""
        data_path = f"tournaments/{self.model_id}.json"
        write_json(self.to_dict(), data_path)

    def sorted_players(self):
        """Return a sorted list of players based on their score."""
        sorted_list = list(self.player_list)
        random.shuffle(sorted_list)
        return sorted(sorted_list, key=self.calculate_player_score, reverse=True)

    def matchmaking(self):
        """Matchmaking for the round. Return a list of matches."""
        match_list = []
        remaining = self.sorted_players()
        while remaining:
            player1 = remaining.pop(0)
            already_played = self.opponents_played(player1)
            player2 = None
            for candidate in remaining:
                if candidate not in already_played:
                    player2 = candidate
                    break
            if not player2:
                player2 = remaining[0]
            remaining.remove(player2)
            match_list.append(Match(player1, player2))
        return match_list

    @classmethod
    def from_dict(cls, data, players_by_id):
        """Create tournament from a dictionary and a player by id dictionary."""
        data["start_time"] = datetime.fromisoformat(data["start_time"])
        data["end_time"] = datetime.fromisoformat(data["end_time"]) if data["end_time"] is not None else None
        data["player_list"] = [players_by_id[player_id] for player_id in data["player_list"]]
        data["round_list"] = [Round.from_dict(round_data, players_by_id) for round_data in data["round_list"]]
        return cls(**data)

    @classmethod
    def load_all(cls, players):
        """Create all tournaments in the folder data/tournaments."""
        players_by_id = {player.model_id: player for player in players}
        tournaments_data = read_all_json("tournaments")
        return [cls.from_dict(tournament_data, players_by_id) for tournament_data in tournaments_data]
