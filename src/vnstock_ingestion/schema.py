DDL = '''
create schema if not exists market;

create table if not exists market.symbol_prices (
    symbol text not null,
    trade_date date not null,
    open numeric,
    high numeric,
    low numeric,
    close numeric,
    volume bigint,
    source text not null,
    ingested_at timestamptz not null default now(),
    primary key (symbol, trade_date)
);

create index if not exists idx_symbol_prices_symbol_date
    on market.symbol_prices (symbol, trade_date desc);
'''
