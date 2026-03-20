from __future__ import annotations

from datetime import date

import pandas as pd
from sqlalchemy import text
from tenacity import retry, stop_after_attempt, wait_fixed
from vnstock import Quote

from vnstock_ingestion.config import settings
from vnstock_ingestion.db import get_engine
from vnstock_ingestion.schema import DDL


def ensure_schema() -> None:
    engine = get_engine()
    with engine.begin() as conn:
        conn.execute(text(DDL))


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def fetch_symbol_history(symbol: str, years: int = 10) -> pd.DataFrame:
    today = date.today()
    try:
        start_date = today.replace(year=today.year - years)
    except ValueError:
        start_date = today.replace(month=2, day=28, year=today.year - years)
    quote = Quote(symbol=symbol.upper(), source=settings.vnstock_source)
    df = quote.history(start=start_date.isoformat(), end=today.isoformat(), interval='1D')
    df = df.rename(columns={'time': 'trade_date'})
    df['trade_date'] = pd.to_datetime(df['trade_date']).dt.date
    keep = [c for c in ['trade_date', 'open', 'high', 'low', 'close', 'volume'] if c in df.columns]
    df = df[keep].copy()
    df['symbol'] = symbol.upper()
    df['source'] = settings.vnstock_source
    return df[['symbol', 'trade_date', 'open', 'high', 'low', 'close', 'volume', 'source']]


def upsert_symbol_history(symbol: str, years: int = 10) -> int:
    df = fetch_symbol_history(symbol=symbol, years=years)
    if df.empty:
        return 0
    engine = get_engine()
    with engine.begin() as conn:
        conn.execute(text('delete from market.symbol_prices where symbol = :symbol'), {'symbol': symbol.upper()})
        df.to_sql('symbol_prices', conn, schema='market', if_exists='append', index=False, method='multi', chunksize=1000)
    return len(df)
