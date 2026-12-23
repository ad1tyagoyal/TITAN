import csv
import os
import webbrowser
from dataclasses import asdict
from typing import Any, cast

import requests
from dotenv import load_dotenv
from fyers_apiv3 import fyersModel

from utils.constants import FYERS_SECURITY_MASTERS_LINK
from utils.date_time import date_to_epoch_ist
from vault.dto.fyers_history_payload import (
    CandleIntervalResolution,
    FyersHistoryPayload,
    HistoryPayloadDateFormat,
)
from vault.dto.fyers_history_response import CandleData, FyersHistoryResponse
from vault.dto.fyers_symbols_master import FyersSymbolMaster


class AccessTokenGenerationError(Exception):
    """Raised when generating the access token fails."""

class HistoryDataFetchError(Exception):
    """Raised when fetching history data fails."""

class FryersAPIClient:
    def __init__(self) -> None:
        load_dotenv()

        app_id = os.getenv("APP_ID", "")
        secret_id = os.getenv("SECRET_ID", "")
        redirect_url = os.getenv("REDIRECT_URL", "")

        session = fyersModel.SessionModel(
            client_id=app_id,
            secret_key=secret_id,
            redirect_uri=redirect_url,
            response_type="code",
            grant_type="authorization_code",
            state="sample_state"
        )

        generate_token_url = session.generate_authcode()
        webbrowser.open(generate_token_url)
        auth_code = input("Enter the generate auth code:")

        session.set_token(auth_code)
        response = session.generate_token()

        try:
            access_token = response["access_token"]
        except KeyError:
            raise AccessTokenGenerationError(f"access_token not found in response: {response}")

        self._fyersModel = fyersModel.FyersModel(
            is_async=False,
            log_path="logs/",
            client_id=app_id,
            token=access_token
        )

    def _make_history_payload(
        self,
        symbol: str,
        candle_interval: CandleIntervalResolution,
        intended_date_format: HistoryPayloadDateFormat,
        start_date: str,
        end_date: str,
        cont_flag: int
    ) -> FyersHistoryPayload:
        """
           Constructs a FyersHistoryPayload object for fetching historical price data.

           Dates should always be provided in 'yyyy-mm-dd' format. If `intended_date_format`
           is 0, the dates will be converted to epoch timestamps (IST timezone). If it is 1,
           the dates will be used as-is in 'yyyy-mm-dd' format.

           Args:
               symbol (str): The symbol for which to fetch historical data.
               candle_interval (CandleIntervalResolution): The candle interval resolution.
               intended_date_format (int): 0 for epoch format, 1 for 'yyyy-mm-dd' format.
               start_date (str): The start date in 'yyyy-mm-dd' format.
               end_date (str): The end date in 'yyyy-mm-dd' format.
               cont_flag (int): Continuous data flag.

           Returns:
               FyersHistoryPayload: The constructed payload object.
        """
        intended_format_start_date = date_to_epoch_ist(start_date) if intended_date_format.value == 0 else start_date
        intended_format_end_date = date_to_epoch_ist(end_date) if intended_date_format.value == 0 else end_date

        payload = FyersHistoryPayload(
            symbol=symbol,
            resolution=candle_interval.value,
            date_format=intended_date_format.value,
            range_from=str(intended_format_start_date),
            range_to=str(intended_format_end_date),
            cont_flag=cont_flag,
            oi_flag=0
        )

        return payload

    def _get_history_prices_for_symbol(
        self,
        symbol: str,
        candle_interval: CandleIntervalResolution,
        intended_date_format: HistoryPayloadDateFormat,
        start_date: str,
        end_date: str,
        cont_flag: int
    ) -> list[CandleData]:
        """
            Fetches historical price data (candles) for a given symbol and time range.

            Constructs a history payload and queries the Fyers API for historical candle data.
            Converts the API response into a list of `CandleData` objects.

            Args:
                symbol (str): The symbol for which to fetch historical data.
                candle_interval (CandleIntervalResolution): The candle interval resolution.
                intended_date_format (HistoryPayloadDateFormat): 0 for epoch, 1 for 'yyyy-mm-dd'.
                start_date (str): The start date in 'yyyy-mm-dd' format.
                end_date (str): The end date in 'yyyy-mm-dd' format.
                cont_flag (int): Continuous data flag.

            Returns:
                list[CandleData]: A list of CandleData objects representing the historical prices.

            Raises:
                HistoryDataFetchError: If the API response indicates an error.
        """
        history_payload = self._make_history_payload(
            symbol=symbol,
            candle_interval=candle_interval,
            intended_date_format=intended_date_format,
            start_date=start_date,
            end_date=end_date,
            cont_flag=cont_flag,
        )

        response = self._fyersModel.history(asdict(history_payload))
        response = cast(dict[str, Any], response)
        result : list[CandleData] = []
        if response["code"] == 200:
            for data in response["candles"]:
                candle_data = CandleData(
                    epoch_time=data[0],
                    open=data[1],
                    high=data[2],
                    low=data[3],
                    close=data[4],
                    volume=data[5]
                )
                result.append(candle_data)

            return result
        else:
            raise HistoryDataFetchError(f"Error fetching data {response[""]}")

    def get_history_prices(
        self,
        symbols: list[str],
        candle_interval: CandleIntervalResolution,
        intended_date_format: HistoryPayloadDateFormat,
        start_date: str,
        end_date: str,
        cont_flag: int
    ) -> list[FyersHistoryResponse]:
        """
            Fetches historical price data for multiple symbols over a specified time range.

            For each symbol in the provided list, retrieves historical candle data using the
            specified interval and date range, and aggregates the results into a list of
            FyersHistoryResponse objects.

            Args:
                symbols (list[str]): List of symbols to fetch historical data for.
                candle_interval (CandleIntervalResolution): The candle interval resolution.
                intended_date_format (HistoryPayloadDateFormat): 0 for epoch, 1 for 'yyyy-mm-dd'.
                start_date (str): The start date in 'yyyy-mm-dd' format.
                end_date (str): The end date in 'yyyy-mm-dd' format.
                cont_flag (int): Continuous data flag.

            Returns:
                list[FyersHistoryResponse]: A list of FyersHistoryResponse objects, each containing
                    the symbol and its corresponding candle data.
        """
        result: list[FyersHistoryResponse] = []
        for symbol in symbols:
            candles_data = self._get_history_prices_for_symbol(
                symbol=symbol,
                candle_interval=candle_interval,
                intended_date_format=intended_date_format,
                start_date=start_date,
                end_date=end_date,
                cont_flag=cont_flag
            )

            history_data = FyersHistoryResponse(
                symbol=symbol,
                candles_data=candles_data
            )

            result.append(history_data)

        return result

    def get_latest_symbols_master(
        self
    ) -> list[FyersSymbolMaster]:
        response = requests.get(FYERS_SECURITY_MASTERS_LINK)
        response.raise_for_status()
        lines = response.text.splitlines()
        csv_reader = csv.reader(lines)

        result: list[FyersSymbolMaster] = []
        for row in csv_reader:
            if not row or row[0] == "Fytoken":
                continue

            symbol_data = FyersSymbolMaster(
                fy_token=int(row[0]),
                symbol_ticker=row[9],
                isin=row[5],
                last_update_date_epoch=date_to_epoch_ist(row[7]),
                expiry_date_epoch=date_to_epoch_ist(row[8]),
                exchange=int(row[10]),
                security_type=int(row[2]),
                currency="INR"
            )
            result.append(symbol_data)

        return result
