"""Match"""
from models.base import BaseModel


class Match(BaseModel):
    """A match between two players and their score."""
    def __init__(self, player1, player2, model_id: str = None):
        """Create a match with unique id and a tuple containing the players and their score."""
        super().__init__(model_id=model_id)
        self.match_score = ([player1, 0], [player2, 0])

    def set_match_score(self, winner):
        """Set the score for the match from the winner or 'draw'."""
        if winner == self.match_score[0][0]:
            self.match_score[0][1] = 1
            self.match_score[1][1] = 0
        elif winner == self.match_score[1][0]:
            self.match_score[0][1] = 0
            self.match_score[1][1] = 1
        elif winner == "draw":
            self.match_score[0][1] = 0.5
            self.match_score[1][1] = 0.5
        else:
            raise ValueError("Résultat non valide, "
                             "le joueur entré n'existe pas dans ce match, "
                             "en cas de match nul il faut écrire 'draw'")

    def to_dict(self):
        """Converts match information into a dictionary with players unique id and their score for this match."""
        result = super().to_dict()

        result.update({"match_score": ([self.match_score[0][0].model_id, self.match_score[0][1]],
                                       [self.match_score[1][0].model_id, self.match_score[1][1]])
                       })
        return result

    @classmethod
    def from_dict(cls, data, players_by_id):
        """Create match from data."""
        player1 = players_by_id[data["match_score"][0][0]]
        player2 = players_by_id[data["match_score"][1][0]]
        match_object = cls(player1, player2, model_id=data["model_id"])
        match_object.match_score[0][1] = data["match_score"][0][1]
        match_object.match_score[1][1] = data["match_score"][1][1]
        return match_object
