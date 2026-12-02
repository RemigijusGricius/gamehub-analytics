import os
from pathlib import Path

DB_PATH = os.getenv(
    "GAMEHUB_DB_PATH",
    "gamehub.duckdb"
)

RAW_DIR = Path(
    os.getenv("GAMEHUB_RAW_DIR", "data/raw")
)

OUTPUT_DIR = Path(
    os.getenv("GAMEHUB_OUTPUT_DIR", "data/exports")
)