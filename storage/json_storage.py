"""Json storage."""
import json
import os


def write_json(data, path):
    """Use data and a path to write a json file."""
    data_path = os.path.join("data", path)
    os.makedirs(os.path.dirname(data_path), exist_ok=True)
    with open(data_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def read_json(path):
    """Use a path to read a json file."""
    data_path = os.path.join("data", path)
    if os.path.exists(data_path):
        with open(data_path, "r", encoding="utf-8") as file:
            return json.load(file)
    else:
        return []


def read_all_json(folder):
    """Use a folder name in data folder to read all the json files it contains and return a list."""
    folder_path = os.path.join("data", folder)
    file_list = os.listdir(folder_path) if os.path.exists(folder_path) else []
    return [read_json(os.path.join(folder, file)) for file in file_list]
