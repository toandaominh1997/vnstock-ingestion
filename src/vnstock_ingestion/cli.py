from __future__ import annotations

import typer

from vnstock_ingestion.db import check_connection
from vnstock_ingestion.ingest import ensure_schema, upsert_symbol_history
from vnstock_ingestion.universe import VN30_SYMBOLS

app = typer.Typer(help='vnstock to PostgreSQL ingestion CLI')


@app.command()
def check_db() -> None:
    ok, detail = check_connection()
    if ok:
        typer.echo(f'OK: {detail}')
    else:
        raise typer.Exit(message=f'FAILED: {detail}', code=1)


@app.command()
def init_db() -> None:
    ensure_schema()
    typer.echo('Schema initialized.')


@app.command()
def ingest(symbols: str = '', years: int = 10) -> None:
    selected = [s.strip().upper() for s in symbols.split(',') if s.strip()] or VN30_SYMBOLS
    ensure_schema()
    total_rows = 0
    for symbol in selected:
        rows = upsert_symbol_history(symbol=symbol, years=years)
        total_rows += rows
        typer.echo(f'Ingested {rows} rows for {symbol}')
    typer.echo(f'Done. Total rows ingested: {total_rows}')


if __name__ == '__main__':
    app()
