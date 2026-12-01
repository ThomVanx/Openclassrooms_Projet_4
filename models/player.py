"""Player"""


class Player:

    def __init__(self,
                 last_name: str,
                 first_name: str,
                 birth_date: str,
                 national_chess_id: str,
                 ):
        """Has a last and first name, a birth date and a national chess id"""
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = birth_date
        self.national_chess_id = national_chess_id

    def to_dict(self):
        return {"last_name": self.last_name,
                "first_name": self.first_name,
                "birth_date": self.birth_date,
                "national_chess_id": self.national_chess_id}
