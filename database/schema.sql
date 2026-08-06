DROP TABLE IF EXISTS market_records;
CREATE TABLE market_records(
    id_record INTEGER PRIMARY KEY AUTOINCREMENT,

    coin_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    symbol TEXT NOT NULL,

    collected_at DATETIME NOT NULL,
    quote_updated_at DATETIME,

    price_usd DECIMAL(30, 12) NOT NULL,

    volume_24h_usd DECIMAL(30, 2),
    volume_change_24h_pct DECIMAL(16, 8),

    percent_change_1h DECIMAL(16, 8),
    percent_change_24h DECIMAL(16, 8),
    percent_change_7d DECIMAL(16, 8),
    percent_change_30d DECIMAL(16, 8),

    market_cap_usd DECIMAL(30, 2),
    market_cap_dominance_pct DECIMAL(16, 8),
    fully_diluted_market_cap_usd DECIMAL(30, 2),

    circulating_supply DECIMAL(38, 12),
    total_supply DECIMAL(38, 12),
    max_supply DECIMAL(38, 12),

    cmc_rank INTEGER,

    UNIQUE(coin_id, collected_at)
);

DROP TABLE IF EXISTS records_log;
CREATE TABLE records_log(
    id_log INTEGER PRIMARY KEY AUTOINCREMENT,

    collected_at DATETIME NOT NULL,

    http_status INTEGER,
    error_code INTEGER NOT NULL DEFAULT 0,
    error_message TEXT,

    credit_count INTEGER NOT NULL DEFAULT 0,

    records_received INTEGER NOT NULL DEFAULT 0,
    records_inserted INTEGER NOT NULL DEFAULT 0
);
