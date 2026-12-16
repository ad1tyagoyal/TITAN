from dataclasses import dataclass
from enum import Enum


class CandleIntervalResolution(Enum):
    FIVE_SECONDS = "5S"
    TEN_SECONDS = "10S"
    FIFTEEN_SECONDS = "15S"
    THIRTY_SECONDS = "30S"
    FORTYFIVE_SECONDS = "45S"
    ONE_MINUTE = "1"
    TWO_MINUTES = "2"
    THREE_MINUTES = "3"
    FIVE_MINUTES = "5"
    TEN_MINUTES = "10"
    FIFTEEN_MINUTES = "15"
    TWENTY_MINUTES = "20"
    THIRTY_MINUTES = "30"
    SIXTY_MINUTES = "60"
    ONE_TWENTY_MINUTES = "120"
    TWO_FORTY_MINUTES = "240"
    ONE_DAY = "1D"
    ONE_WEEK = "1W"
    ONE_MONTH = "1M"

class HistoryPayloadDateFormat(Enum):
    EPOCH_VALUE = 0
    NORMAL_VALUE = 1

@dataclass
class FyersHistoryPayload:
    symbol: str
    resolution: str
    date_format: int
    range_from: str
    range_to: str
    cont_flag: int
    oi_flag: int
