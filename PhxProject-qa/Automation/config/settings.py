"""Project defaults. Edit the URL or wait limits here."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports"

BASE_URL = "https://www.saucedemo.com/"
DEFAULT_BROWSER = "chrome"
WAIT_SECONDS = 10
PAGE_LOAD_SECONDS = 60
