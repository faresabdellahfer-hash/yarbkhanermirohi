import json
import os
from models import Tache, Publication, Reunion, Chapitre, These

DATA_FILE = "taches.json"
THESE_FILE = "these.json"


def _load_raw():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def _save_raw(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def charger_taches():
    raw = _load_raw()
    taches = []
    for d in raw:
        t = d.get("type", "tache")
        if t == "publication":
            taches.append(Publication.from_dict(d))
        elif t == "réunion":
            taches.append(Reunion.from_dict(d))
        elif t == "chapitre":
            taches.append(Chapitre.from_dict(d))
        else:
            taches.append(Tache.from_dict(d))
    return taches


def sauvegarder_taches(taches):
    _save_raw([t.to_dict() for t in taches])


def get_next_id(taches):
    if not taches:
        return 1
    return max(t.id for t in taches) + 1


def charger_these():
    if not os.path.exists(THESE_FILE):
        return None
    with open(THESE_FILE, "r", encoding="utf-8") as f:
        try:
            return These.from_dict(json.load(f))
        except (json.JSONDecodeError, KeyError):
            return None


def sauvegarder_these(these):
    with open(THESE_FILE, "w", encoding="utf-8") as f:
        json.dump(these.to_dict(), f, ensure_ascii=False, indent=2)
