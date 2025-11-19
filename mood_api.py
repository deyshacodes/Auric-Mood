<<<<<<< HEAD
from datetime import datetime as dt
import os
import json
from typing import List, Optional

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

CONFIG_FILE = "user_config.json"
AURA_FILE = "moods.csv"

app = FastAPI()

# ------ Models ------

class NamePayload(BaseModel):
    name: str


class MoodPayload(BaseModel):
    mood: str  # label like "happy", "neutral", etc.
    note: str = ""


class MoodEntry(BaseModel):
    timestamp: str
    mood: str
    note: str


class MoodStats(BaseModel):
    count: int
    avg_mood: Optional[float]
    best: Optional[float]
    worst: Optional[float]


# ------ Helper Functions ------

def load_username() -> Optional[str]:
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, "r") as f:
        data = json.load(f)
    return data.get("name")


def save_username(name: str) -> None:
    with open(CONFIG_FILE, "w") as f:
        json.dump({"name": name}, f)


def read_moods() -> List[MoodEntry]:
    if not os.path.exists(AURA_FILE):
        return []

    entries: List[MoodEntry] = []

    with open(AURA_FILE, "r") as f:
        for line in f:
            clean_line = line.strip()
            if not clean_line:
                continue

            parts = [p.strip() for p in clean_line.split(",")]
            if len(parts) < 3:
                continue

            timestamp, mood, note = parts[0], parts[1], ",".join(parts[2:])
            entries.append(MoodEntry(timestamp=timestamp, mood=mood, note=note))

    return entries


def append_mood(mood: str, note: str) -> MoodEntry:
    now = dt.now()
    timestamp = now.strftime("%m-%d-%Y %H:%M:%S")
    line = f"{timestamp}, {mood}, {note}\n"

    with open(AURA_FILE, "a") as f:
        f.write(line)

    return MoodEntry(timestamp=timestamp, mood=mood, note=note)


# mood → numeric value for stats
mood_to_value = {
    "amazing": 10,
    "great": 9,
    "happy": 8,
    "decent": 7,
    "okay": 6,
    "neutral": 5,
    "off": 4,
    "drained": 3,
    "miserable": 2,
    "spiraling": 1,
}


def compute_stats(entries: List[MoodEntry]) -> MoodStats:
    numeric_values = []

    for e in entries:
        key = e.mood.lower()
        val = mood_to_value.get(key)
        if val is not None:
            numeric_values.append(float(val))

    if not numeric_values:
        return MoodStats(count=0, avg_mood=None, best=None, worst=None)

    count = len(numeric_values)
    avg_mood = sum(numeric_values) / count
    best = max(numeric_values)
    worst = min(numeric_values)

    return MoodStats(count=count, avg_mood=avg_mood, best=best, worst=worst)


# ------ API Routes ------

@app.get("/user")
def get_user():
    """
    Return stored username (or name=None if not set yet).
    """
    name = load_username()
    return {"name": name}


@app.post("/user")
def set_user(payload: NamePayload):
    """
    Set/update username.
    """
    save_username(payload.name)
    return {"status": "ok", "name": payload.name}


@app.get("/moods", response_model=List[MoodEntry])
def get_moods():
    """
    Return full mood history.
    """
    return read_moods()


@app.post("/moods", response_model=MoodEntry)
def post_mood(payload: MoodPayload):
    """
    Log a new mood.
    """
    entry = append_mood(payload.mood, payload.note)
    return entry


@app.get("/stats", response_model=MoodStats)
def get_stats():
    """
    Return stats computed from mood history.
    """
    entries = read_moods()
    stats = compute_stats(entries)
    return stats


# ------ Static Files (frontend) ------

# Serve index.html and other frontend files from the "static" folder at "/"
app.mount("/", StaticFiles(directory="static", html=True), name="static")
=======
from datetime import datetime as dt
import os
import json
from typing import List, Optional

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path  

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "user_config.json"
AURA_FILE = BASE_DIR / "moods.csv"


app = FastAPI()

# ------ Models ------

class NamePayload(BaseModel):
    name: str


class MoodPayload(BaseModel):
    mood: str  #the labels
    note: str = ""


class MoodEntry(BaseModel):
    timestamp: str
    mood: str
    note: str


class MoodStats(BaseModel):
    count: int
    avg_mood: Optional[float]
    best: Optional[float]
    worst: Optional[float]


# ------ Helper Functions ------

def load_username() -> Optional[str]:
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, "r") as f:
        data = json.load(f)
    return data.get("name")


def save_username(name: str) -> None:
    with open(CONFIG_FILE, "w") as f:
        json.dump({"name": name}, f)


def read_moods() -> List[MoodEntry]:
    if not os.path.exists(AURA_FILE):
        return []

    entries: List[MoodEntry] = []

    with open(AURA_FILE, "r") as f:
        for line in f:
            clean_line = line.strip()
            if not clean_line:
                continue

            parts = [p.strip() for p in clean_line.split(",")]
            if len(parts) < 3:
                continue

            timestamp, mood, note = parts[0], parts[1], ",".join(parts[2:])
            entries.append(MoodEntry(timestamp=timestamp, mood=mood, note=note))

    return entries


def append_mood(mood: str, note: str) -> MoodEntry:
    now = dt.now()
    timestamp = now.strftime("%m-%d-%Y %H:%M:%S")
    line = f"{timestamp}, {mood}, {note}\n"

    with open(AURA_FILE, "a") as f:
        f.write(line)

    return MoodEntry(timestamp=timestamp, mood=mood, note=note)


# mood → numeric value for stats
mood_to_value = {
    "amazing": 10,
    "great": 9,
    "happy": 8,
    "decent": 7,
    "okay": 6,
    "neutral": 5,
    "off": 4,
    "drained": 3,
    "miserable": 2,
    "spiraling": 1,
}


def compute_stats(entries: List[MoodEntry]) -> MoodStats:
    numeric_values = []

    for e in entries:
        key = e.mood.lower()
        val = mood_to_value.get(key)
        if val is not None:
            numeric_values.append(float(val))

    if not numeric_values:
        return MoodStats(count=0, avg_mood=None, best=None, worst=None)

    count = len(numeric_values)
    avg_mood = sum(numeric_values) / count
    best = max(numeric_values)
    worst = min(numeric_values)

    return MoodStats(count=count, avg_mood=avg_mood, best=best, worst=worst)


# ------ API Routes ------

@app.get("/user")
def get_user():
    """
    Return stored username (or name=None if not set yet).
    """
    name = load_username()
    return {"name": name}


@app.post("/user")
def set_user(payload: NamePayload):
    """
    Set/update username.
    """
    save_username(payload.name)
    return {"status": "ok", "name": payload.name}


@app.get("/moods", response_model=List[MoodEntry])
def get_moods():
    """
    Return full mood history.
    """
    return read_moods()

@app.get("/mood-graph", response_class=HTMLResponse)
def mood_graph_page():
    with open("static/mood_graph.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/moods", response_model=MoodEntry)
def post_mood(payload: MoodPayload):
    """
    Log a new mood.
    """
    entry = append_mood(payload.mood, payload.note)
    return entry


@app.get("/stats", response_model=MoodStats)
def get_stats():
    """
    Return stats computed from mood history.
    """
    entries = read_moods()
    stats = compute_stats(entries)
    return stats



# ------ Static Files (frontend) ------

# Serve index.html and other frontend files from the "static" folder at "/"
app.mount("/", StaticFiles(directory="static", html=True), name="static")
>>>>>>> 23e3cc1 (inital commit from vscode)
