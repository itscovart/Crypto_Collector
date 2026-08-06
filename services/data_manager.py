from pprint import pprint

from ..tests.currencies_data_example import example


def process_data(response_data):
    collected_at = response_data.get("status", {}).get("timestamp")

    if collected_at is None:
        return []

    credit_count = response_data["status"]["credit_count"]

    records = []

    for coin in response_data["data"]:
        market_info = coin["quote"][0]
        price = market_info.get("price")

        if price is None:
            continue

        record = {
            "coin_id": coin["id"],
            "name": coin["name"],
            "symbol": coin["symbol"],
            "cmc_rank": coin.get("cmc_rank"),
            "collected_at": collected_at,
            "last_updated_at": coin.get("last_updated"),
            "price_usd": price,
            "volume_24h_usd": market_info.get("volume_24h"),
            "volume_change_24h_pct": market_info.get("volume_change_24h"),
            "percent_change_1h": market_info.get("percent_change_1h"),
            "percent_change_24h": market_info.get("percent_change_24h"),
            "percent_change_7d": market_info.get("percent_change_7d"),
            "percent_change_30d": market_info.get("percent_change_30d"),
            "market_cap_usd": market_info.get("market_cap"),
            "market_cap_dominance_pct": market_info.get("market_cap_dominance"),
            "fully_diluted_market_cap_usd": market_info.get("fully_diluted_market_cap"),
            "circulating_supply": coin.get("circulating_supply"),
            "max_supply": coin.get("max_supply"),
            "total_supply": coin.get("total_supply"),
        }
        records.append(record)

    return records
