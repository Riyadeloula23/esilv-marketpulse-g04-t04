import yfinance as yf

from providers import LOOKBACKS, normalize_market_rows

YAHOO_SYMBOLS = {
    "AAPL": "AAPL",
    "TSLA": "TSLA",
    "BRK-B": "BRK-B",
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
    if period not in LOOKBACKS or interval != "1d":
        raise ValueError("Expected a supported lookback and daily interval")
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
        try:
            day = timestamp.strftime("%Y-%m-%d")
        except (AttributeError, TypeError, ValueError) as exc:
            raise ValueError(f"Missing or invalid date for {canonical_ticker}") from exc
        rows.append(
            {
                "date": day,
                "ticker": canonical_ticker,
                "open": row["Open"],
                "high": row["High"],
                "low": row["Low"],
                "close": row["Close"],
                "volume": row["Volume"],
            }
        )

    return normalize_market_rows(rows, canonical_ticker)
