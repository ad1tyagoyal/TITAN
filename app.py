# from vault.connectors.fryers_api_client import FryersAPIClient
from vault.dto.fyers_history_payload import (
    CandleIntervalResolution,
    # HistoryPayloadDateFormat,
)
from vault.transforms.normalize import normalize_test

if __name__ == "__main__":
    # client = FryersAPIClient()
    candle_interval = CandleIntervalResolution.ONE_MINUTE

    # history_data = client.get_history_prices(
    #     symbols=["NSE:SBIN-EQ", "NSE:RELIANCE-EQ"],
    #     candle_interval=CandleIntervalResolution.ONE_DAY,
    #     intended_date_format=HistoryPayloadDateFormat.EPOCH_VALUE,
    #     start_date="2025-03-09",
    #     end_date="2025-03-12",
    #     cont_flag=1
    # )

    # symbols_master_data = client.get_latest_symbols_master()
    # print(len(symbols_master_data))
    # print(symbols_master_data[0])

    normalize_test(candle_interval=candle_interval)
