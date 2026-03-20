# vnstock_ingestion

A small data platform starter for ingesting vnstock market data into PostgreSQL.

## What it does
- checks PostgreSQL connectivity first
- creates a `market.symbol_prices` table
- fetches historical OHLCV data from vnstock
- upserts one symbol at a time into PostgreSQL
- defaults to a VN30-style symbol universe

## Setup
```bash
cd vnstock_ingestion
cp .env.example .env
uv sync
```

## Check PostgreSQL connection
```bash
uv run vnstock-ingest check-db
```

## Initialize database schema
```bash
uv run vnstock-ingest init-db
```

## Ingest VN30 data
```bash
uv run vnstock-ingest ingest --years 10
```

## Ingest selected symbols
```bash
uv run vnstock-ingest ingest --symbols FPT,HPG,VCB --years 10
```

## Current status from this environment
The first TCP connectivity check to `toandaominh1997.com:5432` timed out, so the remote PostgreSQL server was not reachable from this runtime during setup.
