"""Central application settings."""
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = Path(os.getenv("ZENTRIX_DB_PATH", str(DATA_DIR / "zentrix.db")))
API_URL = os.getenv("ZENTRIX_API_URL", "http://127.0.0.1:8000")
ANOMALY_CONTAMINATION = float(os.getenv("ZENTRIX_ANOMALY_CONTAMINATION", "0.04"))
