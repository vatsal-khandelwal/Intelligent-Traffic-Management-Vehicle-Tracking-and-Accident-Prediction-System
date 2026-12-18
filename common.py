from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
RAW = DATA / "raw"
TRAFFIC = RAW / "Metro_Interstate_Traffic_Volume.csv.gz"
CRASH = RAW / "chicago_crashes.csv"

def csv_input(path):
    """Give a useful error instead of an obscure traceback for missing downloads."""
    path = Path(path)
    if not path.is_file() and path.suffix == ".gz":
        path = path.with_suffix("")
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path.name}. Follow README.md: Download datasets.")
    return pd.read_csv(path, low_memory=False)

def columns_required(df, columns):
    missing = set(columns) - set(df.columns)
    if missing:
        raise ValueError(f"Missing CSV columns: {sorted(missing)}. Check the source file.")

def save_csv(df, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
