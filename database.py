import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/habits.json")


def load_data():
    """
    Loads habit data from the JSON file.
    Returns an empty list if the file doesn't exist or is invalid.
    """

    if not os.path.exists(DATA_PATH):
        return []

    try:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            # ensure list exist
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_data(data):
    """
    Saves the list of habits into the JSON file.
    Automatically creates the data folder if missing.
    """
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
