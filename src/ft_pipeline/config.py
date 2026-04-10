import json


def load_config(path) -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
