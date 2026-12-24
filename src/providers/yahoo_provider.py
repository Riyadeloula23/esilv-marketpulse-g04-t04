import yfinance as yf

from providers import normalize_market_rows

YAHOO_SYMBOLS = {
    "AAPL": "AAPL",
    "SP500": "^GSPC",
}


def fetch_yahoo_prices(
    symbol,
    canonical_ticker,
    period="1mo",
    interval="1d",
):
    """Retrieve daily raw closes. Never silently substitute a local fixture."""
    if YAHOO_SYMBOLS.get(canonical_ticker) != symbol:
        raise ValueError(f"Unsupported Yahoo symbol/ticker pair: {symbol}/{canonical_ticker}")
    if period != "1mo" or interval != "1d":
        raise ValueError("The CORE comparison requires period='1mo' and interval='1d'")
    try:
        history = yf.Ticker(symbol).history(
            period=period,
            interval=interval,
            auto_adjust=False,
            timeout=15,
            raise_errors=True,
        )
    except Exception as exc:
        raise RuntimeError(f"Yahoo Finance retrieval failed for {symbol}: {exc}") from exc

    if history.empty:
        raise ValueError(f"No Yahoo Finance data returned for {symbol}")
    if not {"Open", "High", "Low", "Close", "Volume"}.issubset(history.columns):
        raise ValueError(f"Incomplete Yahoo Finance OHLCV data for {symbol}")

    rows = []

    for timestamp, row in history.iterrows():
        rows.append(
            {
                "date": timestamp.strftime("%Y-%m-%d"),
                "ticker": canonical_ticker,
                "open": row["Open"],
                "high": row["High"],
                "low": row["Low"],
                "close": row["Close"],
                "volume": row["Volume"],
            }
        )

    return normalize_market_rows(rows, canonical_ticker)
