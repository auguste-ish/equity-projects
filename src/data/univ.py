import datetime as dt
from pathlib import Path

import pandas as pd


def load_sp500_univ(
    asof_date: dt.datetime,
) -> pd.DataFrame:
    path = (
        Path(__file__).resolve().parents[1]
        / "assets"
        / "sp500"
        / f"{asof_date:%Y%m%d}_IVV_holdings.csv"
    )
    df = pd.read_csv(path)
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df["as_of_date"] = pd.to_datetime(df["as_of_date"])
    return df