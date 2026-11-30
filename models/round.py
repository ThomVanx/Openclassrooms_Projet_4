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
