"""Round"""
from datetime import datetime
from models.base import BaseModel
from models.match import Match


class Round(BaseModel):
    """A round of matches."""
    def __init__(self,
                 round_number: int,
                 start_time: datetime = None,
                 end_time: datetime = None,
                 match_list: list = None,
                 model_id: str = None
                 ):
        """Create a round with unique id, round number, start and end time, the round's match list."""
        super().__init__(model_id=model_id)
        self.round_number = round_number
        self.start_time = start_time if start_time is not None else datetime.now()
        self.end_time = end_time
        self.match_list = match_list if match_list is not None else []

    def set_end_time(self):
        """Set the end time of the round."""
        self.end_time = datetime.now()

    def get_round_name(self):
        """Get the name of the round based on its number."""
        return f"Round {self.round_number}"

    def to_dict(self):
        """Convert round information into a dictionary."""
        result = super().to_dict()
        start_time_to_str = self.start_time.isoformat()
        end_time_to_str = self.end_time.isoformat() if self.end_time is not None else None
        matches_to_list = [each_match.to_dict() for each_match in self.match_list]
        result.update({"round_number": self.round_number,
                       "start_time": start_time_to_str,
                       "end_time": end_time_to_str,
                       "match_list": matches_to_list})
        return result

    @classmethod
    def from_dict(cls, data, players_by_id):
        """Create round from data."""
        data["start_time"] = datetime.fromisoformat(data["start_time"])
        data["end_time"] = datetime.fromisoformat(data["end_time"]) if data["end_time"] is not None else None
        data["match_list"] = [Match.from_dict(match_data, players_by_id) for match_data in data["match_list"]]
        return cls(**data)
