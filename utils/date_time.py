from datetime import datetime
from zoneinfo import ZoneInfo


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
