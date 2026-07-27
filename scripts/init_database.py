from pathlib import Path
from finance.database import initialize_database

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = PROJECT_ROOT / "data" / "finance.db"

DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
initialize_database(DATABASE_PATH)
