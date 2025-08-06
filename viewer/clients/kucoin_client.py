import requests
from typing import List
from django.conf import settings
from viewer.dtos.candle_dto import CandleDTO


def fetch_candles(symbol: str, starts_at: int, ends_at: int) -> List[CandleDTO]:
    params = {
        'type': '5min',
        'symbol': symbol,
        'startAt': starts_at,
        'endAt': ends_at,
    }
    response = requests.get(settings.KUCOIN_BASE_URL, params=params)
    response.raise_for_status()
    data = response.json()
    if data['code'] != '200000':
        raise Exception('Invalid response from kucoin')

    response_candles = data['data']
    candles = []
    for candle in response_candles:
        candle_dto = CandleDTO(
            symbol=symbol,
            timestamp=int(candle[0]),
            open_price=float(candle[1]),
            close_price=float(candle[2]),
            high_price=float(candle[3]),
            low_price=float(candle[4]),
            volume=float(candle[5]),
            amount=float(candle[6]),
        )
        candles.append(candle_dto)

    return candles
