import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data/habits.json")

# data load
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

# data save
def save_data(data):
    """
    Saves the list of habits into the JSON file.
    Automatically creates the data folder if missing.
    """
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# data update
def update_habit(old_name: str, new_name: str = None, new_description: str = None, new_date: str = None):
    """
    Updates a habit's name, description, or date.
    Only updates fields that are provided (non-None).
    """
    data = load_data()
    updated = False

    for habit in data:
        if habit["name"].lower() == old_name.lower():
            if new_name:
                habit["name"] = new_name
            if new_description:
                habit["description"] = new_description
            if new_date:
                habit["date"] = new_date
            updated = True
            break

    if updated:
        save_data(data)
        return True
    return False

