import json
import os


def write_json(data, path):
    os.makedirs("data", exist_ok=True)
    with open(os.path.join("data", path), "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def read_json(path):
    if os.path.exists(os.path.join("data", path)):
        with open(os.path.join("data", path), "r", encoding="utf-8") as file:
            return json.load(file)
    else:
        return []


def save_players(player_list):
    players_to_dict = [each_player.to_dict() for each_player in player_list]
    write_json(players_to_dict, "players.json")


def load_players(path):
    return read_json(path)
