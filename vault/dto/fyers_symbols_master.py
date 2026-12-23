from dataclasses import dataclass
from enum import Enum


class ExchangeCode(Enum):
    # https://fyers.in/api-docs/v3/api/appendix/exchanges/
    NSE = 10
    MCX = 11
    BSE = 12

class SecurityCode(Enum):
    # https://fyers.in/api-docs/v3/api/appendix/instrument-types/
    Equity = 0
    ETF = 9

class Currency(Enum):
    INR = "INR"
    USD = "USD"

@dataclass
class FyersSymbolMaster:
    # fy_token: Constructed by concatenating:
    # - Exchange code (2 digits): Identifies the exchange (e.g., NSE, BSE)
    # - Segment code (2 digits): Identifies the market segment (e.g., equity, derivatives)
    # - Expiry (6 digits, YYMMDD): Expiry date for derivatives; blank or zeros for equities
    # - Exchange token (2-6 digits): The token assigned by the exchange for the symbol
    # 101000000016921,20 MICRONS LTD,0,1,0.01,INE144J01027,0915-1530|1815-1915:,2026-12-18,,NSE:20MICRONS-EQ,10,10,16921,20MICRONS,16921,-1.0,XX,101000000016921,None,1,2.0

    fy_token: int
    symbol_ticker: str
    isin: str
    last_update_date_epoch: int
    expiry_date_epoch: int
    exchange: int
    security_type: int
    currency: str
