import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NASA_API_KEY")
if not API_KEY:
    raise RuntimeError("NASA_API_KEY не задан. Создайте .env и укажите ключ.")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

ROVERS = ("Curiosity", "Perseverance", "DeepSpace", "SolarSystem")


def ensure_static_dirs() -> None:
    for rover in ROVERS:
        (STATIC_DIR / rover).mkdir(parents=True, exist_ok=True)
