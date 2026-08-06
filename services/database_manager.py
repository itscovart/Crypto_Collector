from ..utils.query_loader import get_query


def save_records(connection, data):
    INSERT_QUERY = get_query("insert_records.sql")
    cursor = connection.cursor()
    for record in data:
        cursor.execute(
            INSERT_QUERY,
            (
                record["coin_id"],
                record["name"],
                record["symbol"],
                record["collected_at"],
                record["last_updated_at"],
                record["price_usd"],
                record["volume_24h_usd"],
                record["volume_change_24h_pct"],
                record["percent_change_1h"],
                record["percent_change_24h"],
                record["percent_change_7d"],
                record["percent_change_30d"],
                record["market_cap_usd"],
                record["market_cap_dominance_pct"],
                record["fully_diluted_market_cap_usd"],
                record["circulating_supply"],
                record["total_supply"],
                record["max_supply"],
                record["cmc_rank"],
            ),
        )

        connection.commit()
