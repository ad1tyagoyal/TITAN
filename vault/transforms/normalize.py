import polars as pl
from vault.dto.fyers_history_response import FyersHistoryResponse


def build_symbol_data_polars_df(history_data: FyersHistoryResponse) -> pl.DataFrame:
    return None

def normalize_data(data: list[FyersHistoryResponse]):
    pass
