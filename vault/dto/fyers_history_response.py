from dataclasses import dataclass


@dataclass
class CandleData:
    epoch_time: int
    open: float
    high: float
    low: float
    close: float
    volume: int

@dataclass
class FyersHistoryResponse:
    symbol: str
    candles_data: list[CandleData]
