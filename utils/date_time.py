from datetime import datetime
from zoneinfo import ZoneInfo

from vault.dto.fyers_history_payload import CandleIntervalResolution


def date_to_epoch_ist(date_str: str) -> int:
    """Converts date (yyyy-mm-dd) to epoch seconds"""
    if len(date_str.strip()) == 0 or date_str in ("", "None", None): return -1
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    dt_ist = dt.replace(tzinfo=ZoneInfo("Asia/Kolkata"))
    return int(dt_ist.timestamp())

def epoch_to_date_ist(epoch: int) -> str:
    """Converts epoch seconds to date (yyyy-mm-dd)"""
    dt_ist = datetime.fromtimestamp(epoch, ZoneInfo("Asia/Kolkata"))
    return dt_ist.strftime("%Y-%m-%d")

def candle_interval_to_seconds(candle_interval: CandleIntervalResolution) -> int:
    mapping = {
            CandleIntervalResolution.FIVE_SECONDS: 5,
            CandleIntervalResolution.TEN_SECONDS: 10,
            CandleIntervalResolution.FIFTEEN_SECONDS: 15,
            CandleIntervalResolution.THIRTY_SECONDS: 30,
            CandleIntervalResolution.FORTYFIVE_SECONDS: 45,
            CandleIntervalResolution.ONE_MINUTE: 60,
            CandleIntervalResolution.TWO_MINUTES: 2 * 60,
            CandleIntervalResolution.THREE_MINUTES: 3 * 60,
            CandleIntervalResolution.FIVE_MINUTES: 5 * 60,
            CandleIntervalResolution.TEN_MINUTES: 10 * 60,
            CandleIntervalResolution.FIFTEEN_MINUTES: 15 * 60,
            CandleIntervalResolution.TWENTY_MINUTES: 20 * 60,
            CandleIntervalResolution.THIRTY_MINUTES: 30 * 60,
            CandleIntervalResolution.SIXTY_MINUTES: 60 * 60,
            CandleIntervalResolution.ONE_TWENTY_MINUTES: 120 * 60,
            CandleIntervalResolution.TWO_FORTY_MINUTES: 240 * 60,
            CandleIntervalResolution.ONE_DAY: 24 * 60 * 60,
            CandleIntervalResolution.ONE_WEEK: 7 * 24 * 60 * 60,
            CandleIntervalResolution.ONE_MONTH: 30 * 24 * 60 * 60,  # Approximate month as 30 days
        }
    return mapping[candle_interval]
