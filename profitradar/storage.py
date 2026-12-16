import json
import os

from profitradar.models.shop import Shop

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "profitradar.json")


def save_shop(shop, path=DATA_FILE):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(shop.to_dict(), file, indent=2)

def load_shop(path=DATA_FILE):
    if not os.path.exists(path):
        return Shop()
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        return Shop.from_dict(data)
    except (json.JSONDecodeError, KeyError, ValueError) as error:
        raise ValueError(f"Could not read {path}: {error}")