from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from viewer.models import Candle
from viewer.clients.kucoin_client import fetch_candles
from django.conf import settings


@shared_task
def fetch_all_markets():
    from django.conf import settings
    for symbol in settings.KUCOIN_MARKETS:
        fetch_market_candles.delay(symbol)


@shared_task
def fetch_market_candles(symbol: str):
    try:
        last_candle = Candle.objects.filter(market=symbol).order_by('-time').first()
        if last_candle is None:
            starts_at = int((timezone.now() - timedelta(days=1)).timestamp())
            ends_at = starts_at + (60 * 60 * 24)
            is_fresh = False
        elif last_candle.time < timezone.now().timestamp() - getattr(settings, 'FETCH_DELAY_SECONDS'):
            starts_at = int(last_candle.time)
            ends_at = starts_at + (60 * 60 * 24)
            is_fresh = False
        else:
            starts_at = int(last_candle.time)
            ends_at = 0
            is_fresh = True

        save_market_candles(symbol, starts_at, ends_at)
        if not is_fresh:
            fetch_market_candles(symbol)

    except Exception as e:
        return f"{symbol}: Error - {str(e)}"


def save_market_candles(symbol: str, starts_at: int, ends_at: int):
    candle_dtos = fetch_candles(symbol, starts_at, ends_at)
    for candle_dto in candle_dtos:
        try:
            Candle(
                time=candle_dto.timestamp,
                market=candle_dto.symbol,
                open_price=candle_dto.open_price,
                close_price=candle_dto.close_price,
                high_price=candle_dto.high_price,
                low_price=candle_dto.low_price,
                volume=candle_dto.volume,
                amount=candle_dto.amount,
            ).save()

            print(f"{candle_dto.timestamp} saved")

        except Exception as e:
            return f"{candle_dto.timestamp}: Error - {str(e)}"
    return True
