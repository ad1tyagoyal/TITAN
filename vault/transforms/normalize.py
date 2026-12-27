from dataclasses import asdict

import polars as pl

from utils.date_time import candle_interval_to_seconds
from vault.dto.fyers_history_payload import CandleIntervalResolution
from vault.dto.fyers_history_response import CandleData, FyersHistoryResponse
from vault.schema.history_data_schema import candles_data_schema


def _build_candle_df(candles_data: list[CandleData]) -> pl.DataFrame:
    candles_dict = [asdict(candle_data) for candle_data in candles_data]
    candle_df = pl.DataFrame(
        data=candles_dict,
        schema=candles_data_schema
    )
    return candle_df

def _sort_candles_data_by_time(candles_data: pl.DataFrame):
    return candles_data.sort("epoch_time")

def _handle_missing_values(candles_data: pl.DataFrame, candle_interval: CandleIntervalResolution):
    # candles_data is already sorted by time
    # TODO: use NumPy for better performance
    candle_gap = candle_interval_to_seconds(candle_interval)
    missing_candles: list[CandleData] = []
    for idx in range(1, len(candles_data)):
        curr_bar_epoch_time = candles_data.item(row=idx, column="epoch_time")
        prev_bar_epoch_time = candles_data.item(row=idx-1, column="epoch_time")
        # No gap in consecutive candles
        if (curr_bar_epoch_time-prev_bar_epoch_time) <= candle_gap:
            continue

        missing_candles_count = ((curr_bar_epoch_time-prev_bar_epoch_time)//candle_gap) - 1
        missing_candle_epoch_time = prev_bar_epoch_time
        for _ in range(missing_candles_count):
            missing_candle = CandleData(
                epoch_time=(missing_candle_epoch_time + candle_gap),
                open=candles_data.item(row=idx-1, column="open"),
                high=candles_data.item(row=idx-1, column="high"),
                low=candles_data.item(row=idx-1, column="low"),
                close=candles_data.item(row=idx-1, column="close"),
                volume=0
            )
            missing_candle_epoch_time += candle_gap
            missing_candles.append(missing_candle)

    missing_candles_df = _build_candle_df(missing_candles)
    candles_data = pl.concat([candles_data, missing_candles_df])
    candles_data = _sort_candles_data_by_time(candles_data)
    return candles_data

def _remove_duplicates(candles_data: pl.DataFrame):
    candles_data = candles_data.unique(
        subset=["epoch_time"],
        keep="first",
        maintain_order=True
    )
    return candles_data

def _filter_outliers(candles_data: pl.DataFrame):
    # TODO: implementation
    return candles_data

def _corporate_Action_adjustments(candles_data: pl.DataFrame):
    #TODO: implementation
    return candles_data

def _add_derived_features(candles_data: pl.DataFrame):
    # TODO: add moving average, implied volatility etc
    return candles_data


def _normalize_symbol_data(data: FyersHistoryResponse, candle_interval: CandleIntervalResolution) -> pl.DataFrame:
    candles_data_df = _build_candle_df(data.candles_data)
    candles_data_df = _sort_candles_data_by_time(candles_data_df)
    candles_data_df = _handle_missing_values(candles_data_df, candle_interval)
    candles_data_df = _remove_duplicates(candles_data_df)
    candles_data_df = _filter_outliers(candles_data_df)
    candles_data_df = _corporate_Action_adjustments(candles_data_df)
    candles_data_df = _add_derived_features(candles_data_df)
    return candles_data_df

def normalize_history_data(data: list[FyersHistoryResponse], candle_interval: CandleIntervalResolution):
    response = []
    for history_response in data:
        normalized_data = _normalize_symbol_data(history_response, candle_interval)
        response.append(normalized_data)
    return response

def normalize_test(candle_interval: CandleIntervalResolution):
    test_candles = [
        CandleData(epoch_time=3, open=100.0, high=105.0, low=99.0, close=104.0, volume=1000),
        CandleData(epoch_time=1, open=98.0, high=102.0, low=97.0, close=100.0, volume=1500),
        CandleData(epoch_time=2, open=101.0, high=106.0, low=100.0, close=105.0, volume=1200),
    ]

    test_history_data = FyersHistoryResponse(
        symbol="TESTSYM",
        candles_data=test_candles
    )
    normalized_candles_data = _normalize_symbol_data(test_history_data, candle_interval)
    print(normalized_candles_data)
