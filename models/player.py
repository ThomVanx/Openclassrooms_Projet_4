"""Player"""
from models.base import BaseModel
from storage.json_storage import write_json, read_json


class Player(BaseModel):
    """The player identity."""
    def __init__(self,
                 last_name: str,
                 first_name: str,
                 birth_date: str,
                 national_chess_id: str,
                 model_id: str = None
                 ):
        """Has a unique id, a last and first name, a birth date and a national chess id."""
        super().__init__(model_id=model_id)
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = birth_date
        self.national_chess_id = national_chess_id

    def to_dict(self):
        """Convert player information into a dictionary."""
        result = super().to_dict()
        result.update({"last_name": self.last_name,
                       "first_name": self.first_name,
                       "birth_date": self.birth_date,
                       "national_chess_id": self.national_chess_id})
        return result

    def save(self):
        """Save player information in a json file named players."""
        old_players_data = read_json("players.json")
        new_players_data = [player for player in old_players_data if player["model_id"] != self.model_id]
        new_players_data.append(self.to_dict())
        write_json(new_players_data, "players.json")

    def remove(self):
        """Remove player information in a json file named players."""
        old_players_data = read_json("players.json")
        new_players_data = [player for player in old_players_data if player["model_id"] != self.model_id]
        write_json(new_players_data, "players.json")

    @classmethod
    def load_all(cls):
        """Return a list of players from the file 'players.json'."""
        players_data = read_json("players.json")
        player_list = [cls(**player) for player in players_data]
        return player_list
