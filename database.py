import json
import os

DATA_FILE = "data.json"


def load_db():
    if not os.path.exists(DATA_FILE):
        return {"salt": None, "check": None, "entries": {}}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_db(db):
    with open(DATA_FILE, "w") as f:
        json.dump(db, f, indent=2)


def add_entry(db, service, username, encrypted_password):
    db["entries"][service.lower()] = {
        "username": username,
        "password": encrypted_password,
    }


def get_entry(db, service):
    return db["entries"].get(service.lower())


def list_entries(db):
    return list(db["entries"].keys())


def delete_entry(db, service):
    return db["entries"].pop(service.lower(), None)
