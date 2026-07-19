import pandas as pd
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "gold_latest.csv"

def get_dashboard_data():
    if not DATA_FILE.exists():
        return pd.DataFrame()

    df = pd.read_csv(DATA_FILE)
    return df