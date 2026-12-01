"""Round"""
from datetime import datetime


class Round:

    def __init__(self,
                 round_number: int,
                 start_time: datetime = None,
                 end_time: datetime = None,
                 match_list: list = None
                 ):
        self.round_number = round_number
        self.start_time = start_time if start_time is not None else datetime.now()
        self.end_time = end_time
        self.match_list = match_list if match_list is not None else []

    def set_end_time(self):
        self.end_time = datetime.now()

    def get_round_name(self):
        return f"Round {self.round_number}"

    def to_dict(self):
        start_time_to_str = self.start_time.isoformat()
        end_time_to_str = self.end_time.isoformat() if self.end_time is not None else None
        matches_to_list = [match.to_list() for match in self.match_list]
        return {"round_number": self.round_number,
                "start_time": start_time_to_str,
                "end_time": end_time_to_str,
                "match_list": matches_to_list}
