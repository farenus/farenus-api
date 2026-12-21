import pathlib
import time
import tomllib

import dotenv

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[2]

ENV_FILE = dotenv.dotenv_values(PROJECT_ROOT / ".env")

with (PROJECT_ROOT / "pyproject.toml").open("rb") as file:
    META = tomllib.load(file)["project"]

DATABASE_BACKEND = (ENV_FILE.get("DATABASE_BACKEND") or "sqlite").lower()

SQLITE_PATH = PROJECT_ROOT / "data/local.db"

MARIADB_HOST = ENV_FILE.get("MARIADB_HOST")

MARIADB_PORT = int(ENV_FILE.get("MARIADB_PORT") or 3306)

MARIADB_USER = ENV_FILE.get("MARIADB_USER")

MARIADB_PASSWORD = ENV_FILE.get("MARIADB_PASSWORD")

MARIADB_DATABASE = ENV_FILE.get("MARIADB_DATABASE")

CORS_ORIGINS = [
    origin.strip().rstrip("/")
    for origin in (ENV_FILE.get("CORS_ORIGINS") or "").split(",")
    if origin.strip()
]


def _to_bool(value: str) -> bool:
    if value is None:
        return False
    return value.strip() == "True"


API_DEBUG_MODE = _to_bool(ENV_FILE.get("API_DEBUG_MODE"))

START_TIME = time.time()

MINECRAFT_RCON_HOST = ENV_FILE.get("MINECRAFT_RCON_HOST")
MINECRAFT_RCON_PORT = int(ENV_FILE.get("MINECRAFT_RCON_PORT") or 25575)
MINECRAFT_RCON_PASSWORD = ENV_FILE.get("MINECRAFT_RCON_PASSWORD")
