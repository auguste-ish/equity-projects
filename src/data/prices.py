import pandas as pd
import yfinance as yf


def download_prices(
    tickers: pd.Series,
) -> pd.DataFrame:
    symbols = tickers.dropna().astype(str).unique().tolist()
    df_data = yf.download(
        symbols,
        period="6mo",
        auto_adjust=True,
        progress=True,
        group_by="column",
    )
    df_prices = df_data["Close"]
    if isinstance(df_prices, pd.Series):
        df_prices = df_prices.to_frame(name=symbols[0])
    return df_prices